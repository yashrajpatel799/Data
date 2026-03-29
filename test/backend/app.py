# corrected_url_checker.py
import re
from collections import Counter
from math import log2

import difflib
import numpy as np
import pandas as pd
import tldextract
import colorama
from colorama import Fore, Style
from urllib.parse import urlparse

from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from scipy.sparse import hstack

colorama.init(autoreset=True)

# -----------------------------
# Helper functions
# -----------------------------
def safe_host(url):
    try:
        parsed = urlparse(str(url))
        return parsed.hostname or ""
    except Exception:
        return ""

def safe_path(url):
    try:
        p = urlparse(str(url))
        return (p.path or "") + ("?" + p.query if p.query else "")
    except Exception:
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

def get_domain(url):
    """
    Return a best-effort 'domain.suffix' for a URL.
    Falls back to hostname (including IP) if tldextract can't produce suffix.
    """
    # normalize by ensuring scheme exists so urlparse and tldextract behave consistently
    u = str(url).strip()
    if not u:
        return ""
    if not re.match(r'^[a-zA-Z]+://', u):
        u = "https://" + u
    ext = tldextract.extract(u)
    if ext.suffix:
        return f"{ext.domain}.{ext.suffix}".lower()
    # fallback to hostname
    host = urlparse(u).hostname or ""
    return host.lower()

# -----------------------------
# Whitelist & Blacklist (cleaned)
# (Use lowercase values; keep them simple.)
# -----------------------------
WHITELIST = {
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
    "kedarnath-badrinath.gov.in", "uttarakhandtourism.gov.in", "heliyatra.irctc.co.in"
}
WHITELIST = set(x.lower() for x in WHITELIST)

BLACKLIST = {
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
}
BLACKLIST = set(x.lower() for x in BLACKLIST)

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
# Heuristics for random/unsafe
# -----------------------------
def looks_random_or_unsafe(url):
    domain = get_domain(url)
    path = safe_path(url)

    # 1. Very short domain name (excluding TLD)
    name = domain.split(".")[0] if domain else ""
    if name and len(name) <= 3 and domain not in WHITELIST:
        return True

    # 2. Path contains long hex-like strings (>=8 hex chars)
    if re.search(r"[0-9a-f]{8,}", path.lower()):
        return True

    # 3. Path entropy (very random looking)
    if char_entropy(path) > 4.0:  # tuned threshold
        return True

    return False

# -----------------------------
# Feature extraction
# -----------------------------
keywords = ['login', 'secure', 'update', 'bank', 'verify', 'account']

FEATURE_COLUMNS = [
    'has_https', 'host_len', 'path_len', 'count_digits', 'count_special',
    'count_dashes', 'count_underscore', 'entropy_path',
    'subdomain_count', 'is_ip', 'keyword_flag'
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

# -----------------------------
# Demo training data (very small demo)
# -----------------------------
sample_urls = [
    "https://secure.bankofamerica.com/login",
    "http://192.168.0.1/login",
    "https://www.google.com/search?q=openai",
    "http://paypal.update-info.com/account",
    "https://github.com/",
    "https://amazon.com",
    "http://verify-your-card.info"
]
sample_labels = [1, 1, 0, 1, 0, 0, 1]  # 1=fake, 0=real (toy labels)

feat_matrix, paths = [], []
for u in sample_urls:
    f, p = extract_features(u)
    feat_matrix.append(f)
    paths.append(p)

df = pd.DataFrame(feat_matrix, columns=FEATURE_COLUMNS)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

tfidf = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 5), max_features=2000)
X_tfidf = tfidf.fit_transform(paths)

X_full = hstack([X_scaled, X_tfidf])

model = LogisticRegression(max_iter=2000)
model.fit(X_full, sample_labels)

# -----------------------------
# Prediction / analysis
# -----------------------------
def is_whitelisted(url):
    return get_domain(url).lower() in WHITELIST

def is_blacklisted(url):
    return get_domain(url).lower() in BLACKLIST

def analyze_url(url):
    try:
        # Normalize: if scheme missing, assume https
        u = str(url).strip()
        if u and not re.match(r'^[a-zA-Z]+://', u):
            u = "https://" + u

        # Blacklist quick check
        if is_blacklisted(u):
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print("🧩 Risk Score: 100%")
            print(Fore.RED + "\n🚫 BLOCKED: This domain is on the blacklist.")
            print(Fore.RED + "⚠ Known for unsafe or illegal content. Access denied.")
            return

        similar_bad = looks_like_blacklisted(u)
        if similar_bad:
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print(f"🧩 Risk Score: ~0.90 (typosquat suspicion)")
            print(Fore.RED + f"\n🚫 This looks like a fake or copy of {similar_bad}!")
            print(Fore.RED + "⚠ Treat this as unsafe and avoid visiting.")
            return

        # Whitelist quick check
        if is_whitelisted(u):
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print(Fore.GREEN + "\n✅ This link is WHITELISTED and considered SAFE.")
            print(Fore.CYAN + "🔒 Always double-check before entering sensitive details.")
            return

        similar = looks_like_whitelisted(u)
        if similar:
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print(Fore.YELLOW + "\n⚠ WARNING: This link looks SIMILAR to a known safe site!")
            print(Fore.YELLOW + f"🔍 It closely resembles: {similar}")
            print(Fore.RED + "🚫 Be cautious! This could be a phishing attempt.")
            return

        # HTTP-only sites (insecure)
        if u.lower().startswith("http://"):
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print("🧩 Risk Score: 1.00")
            print(Fore.RED + "🚫 BLOCKED: This site uses HTTP (not secure).")
            print(Fore.YELLOW + "⚠ Always use HTTPS to protect your data.")
            return

        # Heuristic checks
        if looks_random_or_unsafe(u):
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print("🧩 Risk Score: 0.95")
            print(Fore.RED + "🚫 BLOCKED: Domain/path looks random or unsafe.")
            print(Fore.YELLOW + "⚠ Suspicious patterns: short domain or random token in path.")
            return

        # Religious/pilgrimage-specific check (example)
        religious_keywords = ["kedarnath", "badrinath", "char-dham", "pooja", "yatra"]
        if any(k in get_domain(u) for k in religious_keywords) and not is_whitelisted(u):
            print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
            print(Fore.RED + "🚫 BLOCKED: Suspicious religious service domain. Use only official portals.")
            return

        # Otherwise, run through ML model
        features, path = extract_features(u)
        df_input = pd.DataFrame([features], columns=FEATURE_COLUMNS)
        X_scaled_in = scaler.transform(df_input)
        X_tfidf_in = tfidf.transform([path])
        X_input = hstack([X_scaled_in, X_tfidf_in])
        pred_prob = float(model.predict_proba(X_input)[0, 1])

    except Exception as e:
        print(Fore.RED + f"❌ Error analyzing URL: {e}")
        return

    print(f"\n🔗 URL: {Fore.CYAN}{url}{Style.RESET_ALL}")
    print(f"🧩 Risk Score: {pred_prob:.2f}")

    if pred_prob > 0.5:
        print(Fore.RED + "\n⚠ WARNING: This link looks suspicious or FAKE!")
        print(Fore.RED + "🚫 Do NOT enter personal information or passwords.")
        print(Fore.YELLOW + "\n💡 Safety Tips:")
        print(Fore.YELLOW + "  • Check for spelling errors in the domain.")
        print(Fore.YELLOW + "  • Avoid clicking unknown links from messages or emails.")
        print(Fore.YELLOW + "  • Use tools like VirusTotal to scan links.")
    else:
        print(Fore.GREEN + "\n✅ This link appears REAL and safe to visit.")
        print(Fore.CYAN + "🔒 Still, ensure it's an official website before entering details.")

# -----------------------------
# Interactive Run
# -----------------------------
if __name__ == "__main__":
    print(Fore.MAGENTA + "=== 🔍 URL Safety Checker ===")
    user_url = input("Enter a URL to analyze: ").strip()
    if not user_url:
        print("No URL entered. Exiting.")
    else:
        # If user didn’t type http:// or https://, assume HTTPS by default
        if not user_url.lower().startswith(("http://", "https://")):
            user_url = "https://" + user_url
        analyze_url(user_url)