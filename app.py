import streamlit as st
from summarizer import summarize_article
from tts_engine import generate_tts
from image_fetcher import get_images
from video_generator import make_video

st.title("🎬 YouTube Assistant (Modular Version)")

article_text = st.text_area("Paste article text here:", height=200)

if st.button("Generate Video"):
    if not article_text.strip():
        st.error("Please paste an article first!")
    else:
        st.info("Summarizing...")
        script = summarize_article(article_text)
        
        st.info("Generating narration...")
        audio_path = generate_tts(script)


        st.info("Fetching images...")
        images = get_images("news", count=3)

        st.info("Assembling video...")
        video_path = make_video(script, audio_path, images)

        st.video(video_path)
        st.success("✅ Video ready!")

