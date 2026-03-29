"""
Single-file Flask app that serves a beautiful frontend and integrates
the URL-safety backend (heuristics + toy ML model). Run: python url_safety_app.py
Open http://127.0.0.1:5000
"""

from flask import Flask, request, jsonify, render_template_string
from urllib.parse import urlparse
from collections import Counter
from math import log2
import re
import difflib
import tldextract
import pandas as pd

# ML imports
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from scipy.sparse import hstack

# -----------------------------
# Helper functions & features
# -----------------------------
def safe_host(url):
    try:
        parsed = urlparse(str(url))
        return parsed.hostname or ""
    except:
        return ""

def safe_path(url):
    try:
        p = urlparse(str(url))
        return (p.path or "") + ("?" + p.query if p.query else "")
    except:
        return ""

def char_entropy(s):
    s = str(s)
    if not s:
        return 0.0
    cnt = Counter(s)
    total = len(s)
    return -sum((c/total) * log2(c/total) for c in cnt.values())

def count_digits(s):
    return sum(c.isdigit() for c in str(s))

def count_special(s):
    return sum(not c.isalnum() for c in str(s))

def count_ip(host):
    return int(bool(re.match(r'^\d{1,3}(\.\d{1,3}){3}$', str(host))))

def normalize_url(u):
    u = str(u).strip()
    if not re.match(r'^[a-zA-Z]+://', u):
        u = "https://" + u
    return u

def get_domain(url):
    u = normalize_url(url)
    ext = tldextract.extract(u)
    if ext.suffix:
        return f"{ext.domain}.{ext.suffix}".lower()
    host = urlparse(u).hostname or ""
    return host.lower()

# -----------------------------
# Whitelist & Blacklist sets
# (trimmed/representative; use full list in production)
# -----------------------------
WHITELIST = set(x.lower() for x in {
    "india.gov.in", "uidai.gov.in", "incometax.gov.in", "passportindia.gov.in", "gst.gov.in",
    "irctc.co.in", "digilocker.gov.in", "mygov.in", "mohfw.gov.in", "ncs.gov.in",
    "sbi.co.in", "hdfcbank.com", "icicibank.com", "axisbank.com", "kotak.com", "bankofbaroda.in",
    "pnbindia.in", "rbi.org.in", "paytm.com", "phonepe.com",
    "amazon.in", "flipkart.com", "snapdeal.com", "myntra.com", "ajio.com", "tatacliq.com",
    "reliancedigital.in", "croma.com", "bigbasket.com", "blinkit.com", "jiomart.com",
    "swiggy.com", "zomato.com",
    "makemytrip.com", "yatra.com", "cleartrip.com", "olacabs.com", "uber.com",
    "timesofindia.indiatimes.com", "hindustantimes.com", "thehindu.com", "ndtv.com",
    "indiatoday.in", "business-standard.com", "moneycontrol.com", "economictimes.indiatimes.com",
    "swayam.gov.in", "nptel.ac.in", "coursera.org", "edx.org", "diksha.gov.in", "nta.ac.in",
    "cbse.gov.in", "jeemains.nta.ac.in",
    "naukri.com", "indeed.co.in", "linkedin.com", "shine.com", "monsterindia.com", "upsconline.nic.in",
    "github.com", "gitlab.com", "stackoverflow.com", "google.com", "microsoft.com", "aws.amazon.com",
    "youtube.com", "netflix.com", "hotstar.com", "primevideo.com", "spotify.com", "jiosaavn.com",
    "gaana.com", "practo.com", "1mg.com", "netmeds.com", "pharmeasy.in",
    "99acres.com", "magicbricks.com", "nobroker.in", "housing.com",
    "wikipedia.org", "quora.com", "britannica.com", "khanacademy.org",
    # Kedarnath/Char-Dham official-ish examples
    "badrinath-kedarnath.gov.in", "uk.gov.in", "registrationandtouristcare.uk.gov.in",
    "kedarnath-badrinath.gov.in", "uttarakhandtourism.gov.in", "heliyatra.irctc.co.in","iitk.ac.in",
    "iitk.ac.in",
    "iitk.ac.in",
    "iitkanpur.ac.in",
    "iitd.ac.in",
    "iitb.ac.in",
    "chatgpt.com",
    "openai.com",
    "microsoft.com",
    "google.com",
    "github.com"
})

BLACKLIST = set(x.lower() for x in {
    "123movies.com", "fmovies.to", "gomovies.sc", "yesmovies.to", "putlocker.com",
    "solarmovie.to", "cineb.net", "watchserieshd.tv", "projectfreetv.fun",
    "xmovies8.tv", "freerechargeclaim.com", "softonic-downloads.com", "freemovieshub.net",
    "cracksoftwaredownload.com", "torrentz2.eu", "extratorrent.ag", "kickass.to", "rarbg.to",
    "getfreegiftcards.com", "win-prizes-now.net", "claimrewardtoday.org",
    # banned-in-India examples (may change over time)
    "tiktok.com", "tiktokcdn.com", "shareit.com", "ucbrowser.com", "likee.com", "wechat.com",
    "pubgmobile.com", "camscanner.com", "shein.com", "clubfactory.com",
    # gambling / high-risk
    "1xbet.com", "bet365.com", "betway.com", "stake.com",
    # adult (examples)
    "pornhub.com", "xvideos.com", "xhamster.com", "redtube.com", "xnxx.com",
    # scam patterns / examples (explicit domains)
    "login-sbi.net", "sbi-secure-login.com", "icici-online-verify.xyz", "paytm-verification-claim.in",
    "gpay-login-update.com", "cheap-brandshoes-discount.com", "flipkart-deals-offer.net",
    "amazon-prime-giftcard-free.in", "incometax-refund-check.org", "free-recharge-now-claim.in",
    "jiohotstar-free-subscription.in", "hotstar-premium-free-claim.com", "get-jio-subscription-free-today.net",
    "jio-offer-account-verify.org", "win-iphone-now-free-offer.com", "diwali-iphone-gift-claim.in"
})

# -----------------------------
# Look-alike checks
# -----------------------------
def looks_like_whitelisted(url):
    domain = get_domain(url)
    for safe in WHITELIST:
        ratio = difflib.SequenceMatcher(None, domain, safe).ratio()
        if ratio > 0.85 and domain != safe:
            return safe
    return None

def looks_like_blacklisted(url):
    domain = get_domain(url)
    for bad in BLACKLIST:
        ratio = difflib.SequenceMatcher(None, domain, bad).ratio()
        if ratio > 0.85 and domain != bad:
            return bad
    return None

# -----------------------------
# Heuristics
# -----------------------------
def looks_random_or_unsafe(url):
    domain = get_domain(url)
    path = safe_path(url)
    name = domain.split(".")[0] if domain else ""
    if name and len(name) <= 3 and domain not in WHITELIST:
        return True
    if re.search(r"[0-9a-f]{8,}", path.lower()):
        return True
    if char_entropy(path) > 4.0:
        return True
    return False

# -----------------------------
# Feature extraction & toy model
# -----------------------------
keywords = ['login','secure','update','bank','verify','account']
FEATURE_COLUMNS = [
    'has_https','host_len','path_len','count_digits','count_special',
    'count_dashes','count_underscore','entropy_path',
    'subdomain_count','is_ip','keyword_flag'
]

def keyword_flag(url):
    url = str(url).lower()
    return int(any(k in url for k in keywords))

def extract_features(url):
    host = safe_host(url)
    path = safe_path(url)
    f = {
        'has_https': int(str(url).lower().startswith("https://")),
        'host_len': len(host),
        'path_len': len(path),
        'count_digits': count_digits(url),
        'count_special': count_special(url),
        'count_dashes': str(url).count('-'),
        'count_underscore': str(url).count('_'),
        'entropy_path': char_entropy(path),
        'subdomain_count': len(host.split('.')) if host else 0,
        'is_ip': count_ip(host),
        'keyword_flag': keyword_flag(url)
    }
    return [f[c] for c in FEATURE_COLUMNS], path

# Toy training dataset (demo only)
sample_urls = [
    "https://secure.bankofamerica.com/login",
    "http://192.168.0.1/login",
    "https://www.google.com/search?q=openai",
    "http://paypal.update-info.com/account",
    "https://github.com/",
    "https://amazon.com",
    "http://verify-your-card.info"
]
sample_labels = [1,1,0,1,0,0,1]

feat_matrix, paths = [], []
for u in sample_urls:
    f, p = extract_features(u)
    feat_matrix.append(f)
    paths.append(p)

df = pd.DataFrame(feat_matrix, columns=FEATURE_COLUMNS)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)
tfidf = TfidfVectorizer(analyzer='char_wb', ngram_range=(2,5), max_features=2000)
X_tfidf = tfidf.fit_transform(paths)
X_full = hstack([X_scaled, X_tfidf])
model = LogisticRegression(max_iter=2000)
model.fit(X_full, sample_labels)

# -----------------------------
# Flask app
# -----------------------------
app = Flask(__name__)

# Beautiful single-file HTML (Tailwind CDN). JS calls /analyze
HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>URL Safety Analyzer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    .glass { background: rgba(255,255,255,0.85); backdrop-filter: blur(6px); }
    .result-card { transition: transform 0.25s, box-shadow 0.25s; }
    .result-card:hover { transform: translateY(-6px); box-shadow: 0 20px 40px rgba(2,6,23,0.12); }
  </style>
</head>
<body class="bg-gradient-to-br from-slate-50 via-white to-slate-100 min-h-screen flex flex-col">
  <header class="w-full py-10 bg-indigo-700 text-white shadow-lg">
    <div class="max-w-4xl mx-auto text-center">
      <h1 class="text-4xl font-extrabold tracking-tight">URL Safety Analyzer</h1>
      <p class="mt-2 text-indigo-100">Enter a URL and get a concise safety result — built for academic demo & presentation.</p>
    </div>
  </header>

  <main class="flex-1 flex items-start justify-center py-12">
    <div class="max-w-3xl w-full px-6">
      <section class="glass rounded-3xl p-8 shadow-xl">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 items-center">
          <div class="md:col-span-2">
            <label class="text-sm text-slate-600">Website URL</label>
            <input id="urlInput" type="text" placeholder="e.g. https://example.com" class="mt-2 w-full p-4 rounded-xl border border-slate-200 focus:ring-2 focus:ring-indigo-300 outline-none text-lg"/>
            <p class="mt-2 text-sm text-slate-500">Tip: You can paste URLs with or without scheme (http/https).</p>
          </div>
          <div class="flex items-center justify-center">
            <button id="checkBtn" onclick="checkURL()" class="w-full bg-indigo-600 hover:bg-indigo-700 text-white py-3 px-6 rounded-xl font-semibold shadow">Check Safety</button>
          </div>
        </div>

        <div id="resultArea" class="mt-8 hidden">
          <div id="card" class="result-card rounded-2xl p-6 flex items-center justify-between">
            <div>
              <div id="statusText" class="text-2xl font-bold"></div>
              <div id="messageText" class="mt-1 text-slate-600"></div>
            </div>
            <div class="text-right">
              <div id="scoreText" class="text-3xl font-extrabold"></div>
              <div id="domainText" class="mt-1 text-sm text-slate-500"></div>
            </div>
          </div>

          <div id="explain" class="mt-4 text-sm text-slate-600"></div>
        </div>
      </section>

      <section class="mt-8 text-center text-slate-500">
        <p>© 2025 — URL Safety Analyzer. For demo only — model is toy-sized; for production use a larger dataset & validations.</p>
      </section>
    </div>
  </main>

<script>
async function checkURL(){
  const btn = document.getElementById('checkBtn');
  const url = document.getElementById('urlInput').value.trim();
  if(!url){ alert('Please enter a URL'); return; }
  btn.disabled = true;
  btn.textContent = 'Checking...';

  try {
    const resp = await fetch('/analyze', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({url})
    });
    const data = await resp.json();
    showResult(data);
  } catch (e){
    alert('Error contacting backend: ' + e);
  } finally {
    btn.disabled = false;
    btn.textContent = 'Check Safety';
  }
}

function showResult(data){
  const area = document.getElementById('resultArea');
  const card = document.getElementById('card');
  const statusText = document.getElementById('statusText');
  const messageText = document.getElementById('messageText');
  const scoreText = document.getElementById('scoreText');
  const domainText = document.getElementById('domainText');
  const explain = document.getElementById('explain');

  area.classList.remove('hidden');

  // styling red/green
  if(data.severity === 'harmful'){
    card.style.background = '#fff0f0';
    card.style.border = '1px solid #ffd6d6';
    statusText.style.color = '#b91c1c'; // red-700
    scoreText.style.color = '#b91c1c';
    statusText.textContent = '⚠ Harmful / BLOCKED';
  } else if (data.severity === 'suspicious'){
    card.style.background = '#fff7ed';
    card.style.border = '1px solid #ffe7c2';
    statusText.style.color = '#b45309'; // amber
    scoreText.style.color = '#b45309';
    statusText.textContent = '⚠ Suspicious — Proceed with caution';
  } else {
    card.style.background = '#f0fff4';
    card.style.border = '1px solid #d1fae5';
    statusText.style.color = '#065f46'; // green-800
    scoreText.style.color = '#065f46';
    statusText.textContent = '✔ Safe';
  }

  messageText.textContent = data.message || '';
  scoreText.textContent = (data.score !== null && data.score !== undefined) ? (Math.round(data.score*100) + '%') : '';
  domainText.textContent = data.domain ? data.domain : '';
  explain.innerHTML = `
    <strong>Analysis:</strong> ${data.reason || '—'}<br/>
    <small class="text-slate-500">Checks: blacklist/whitelist, typosquat, HTTP-only, path randomness, ML score (toy model).</small>
  `;
  // scroll into view a bit
  card.scrollIntoView({behavior:'smooth', block: 'center'});
}
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        payload = request.get_json(force=True)
        url = payload.get('url','').strip()
        if not url:
            return jsonify({'error':'no url provided'}), 400

        # normalize
        norm = normalize_url(url)
        domain = get_domain(norm)

        # quick blacklist
        if domain in BLACKLIST:
            return jsonify({
                'domain': domain,
                'severity': 'harmful',
                'score': 1.0,
                'message': 'This domain is explicitly blacklisted.',
                'reason': 'Domain found in blacklist.'
            })

        similar_bad = looks_like_blacklisted(norm)
        if similar_bad:
            return jsonify({
                'domain': domain,
                'severity': 'harmful',
                'score': 0.92,
                'message': f'This domain looks like a known bad domain: {similar_bad}',
                'reason': 'Typo-squat / look-alike to blacklisted domain.'
            })

        # whitelist check
        if domain in WHITELIST:
            return jsonify({
                'domain': domain,
                'severity': 'safe',
                'score': 0.01,
                'message': 'This domain is whitelisted (official/trusted).',
                'reason': 'Domain present in whitelist.'
            })

        similar_good = looks_like_whitelisted(norm)
        if similar_good:
            return jsonify({
                'domain': domain,
                'severity': 'suspicious',
                'score': 0.6,
                'message': f'This domain looks similar to a trusted domain: {similar_good}. Could be typo-squat.',
                'reason': 'Look-alike to whitelist.'
            })

        # HTTP warnings
        if norm.lower().startswith('http://'):
            return jsonify({
                'domain': domain,
                'severity': 'suspicious',
                'score': 0.85,
                'message': 'Site uses HTTP (not secure). Avoid sending sensitive data.',
                'reason': 'Insecure protocol (HTTP).'
            })

        # heuristics
        if looks_random_or_unsafe(norm):
            return jsonify({
                'domain': domain,
                'severity': 'harmful',
                'score': 0.95,
                'message': 'Domain/path appears random or contains tokens — likely malicious.',
                'reason': 'Random-like path, short host, or hex tokens.'
            })

        # Run toy ML model
        features, path = extract_features(norm)
        df_input = pd.DataFrame([features], columns=FEATURE_COLUMNS)
        X_scaled_in = scaler.transform(df_input)
        X_tfidf_in = tfidf.transform([path])
        X_input = hstack([X_scaled_in, X_tfidf_in])
        score = float(model.predict_proba(X_input)[0,1])

        # interpret
        if score > 0.65:
            severity = 'harmful'
            message = 'High ML score — looks suspicious/malicious.'
        elif score > 0.45:
            severity = 'suspicious'
            message = 'Moderate ML score — be cautious.'
        else:
            severity = 'safe'
            message = 'Low ML score — likely safe (toy model).'

        return jsonify({
            'domain': domain,
            'severity': severity,
            'score': score,
            'message': message,
            'reason': 'Output from heuristics + ML model.'
        })

    except Exception as e:
        return jsonify({'error': f'Exception: {e}'}), 500

if __name__ == "__main__":
    print("Starting URL Safety Analyzer on http://127.0.0.1:5000")
    app.run(debug=True)