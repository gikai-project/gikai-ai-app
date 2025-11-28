import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="一般質問AI評価システム", page_icon="🗳️")

st.title("🗳️ 一般質問 AI自動評価システム")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

question = st.text_area("🟦 一般質問内容を入力してください")
answer = st.text_area("🟩 想定答弁または実際の答弁を入力してください")

if st.button("評価する"):
    with st.spinner("評価中..."):
        # ここにAI呼び出しのコード
        st.success("評価結果を表示します（例）")
