import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_summarizer():
    return pipeline("summarization", model="sonoisa/t5-base-japanese")

summarizer = load_summarizer()

st.title("📝 テキスト要約アプリ")
st.write("長い文章を簡潔に要約します。")

text = st.text_area("文章を入力してください", height=300)

if st.button("要約する"):
    if len(text.strip()) == 0:
        st.warning("文章を入力してください。")
    else:
        with st.spinner("要約中..."):
            summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
            st.subheader("🔍 要約結果")
            st.success(summary[0]['summary_text'])
