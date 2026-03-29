import streamlit as st
from transformers import pipeline
from PIL import Image
import requests
from newspaper import Article

# Load fake news detection model
news_classifier = pipeline("text-classification", model="mrm8488/bert-tiny-finetuned-fake-news-detection")

# Streamlit GUI
st.set_page_config(page_title="AI Verifier Chatbot", layout="centered")
st.title("🧠 AI Chatbot: News & Image Verifier")

mode = st.radio("What would you like to verify?", ["📰 News Link", "🖼️ Image"])

# --- News Link Verification ---
if mode == "📰 News Link":
    news_url = st.text_input("Paste a news article URL:")
    if st.button("Verify News Link"):
        if news_url.strip():
            try:
                article = Article(news_url)
                article.download()
                article.parse()
                article_text = article.text

                st.subheader("📝 Extracted Article:")
                st.write(article_text[:1000] + "...")  # Show first 1000 characters

                result = news_classifier(article_text[:1000])[0]
                label = result['label']
                score = result['score']
                st.success(f"Prediction: **{label}** with confidence **{score:.2f}**")

                # Link to Google Fact Check Tools
                st.markdown(f"[🔍 Search for fact checks](https://toolbox.google.com/factcheck/explorer/search/{article.title})")

            except Exception as e:
                st.error("Failed to extract article. Try a different URL.")
        else:
            st.warning("Please enter a valid news URL.")

# --- Image Verification ---
elif mode == "🖼️ Image":
    uploaded_file = st.file_uploader("Upload an image to verify:", type=["jpg", "jpeg", "png"])
    if uploaded_file and st.button("Check Image Authenticity"):
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        # Replace with real API endpoint and key
        api_url = "https://api.example.com/detect-ai-image"
        api_key = "your_api_key_here"
        files = {"image": uploaded_file.getvalue()}
        headers = {"Authorization": f"Bearer {api_key}"}

        response = requests.post(api_url, files=files, headers=headers)

        if response.status_code == 200:
            result = response.json()
            prediction = result.get("prediction", "Unknown")
            st.success(f"Image is likely: **{prediction}**")
        else:
            st.error("Failed to verify image. Check your API key or try again.")