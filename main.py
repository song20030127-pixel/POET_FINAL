import os
from langchain_openai import ChatOpenAI
import streamlit as st

# ⭐ 환경 변수에서 OPENAI_API_KEY 읽기
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    st.error("❌ OPENAI_API_KEY가 설정되지 않았습니다. Streamlit Secrets에서 키를 등록하세요.")
    st.stop()

# ⭐ ChatOpenAI에 key 전달
chat_model = ChatOpenAI(api_key=OPENAI_API_KEY)

st.title("인공지능 시인")

subject = st.text_input("시의 주제를 입력해주세요.")

if st.button("시 작성"):
    with st.spinner("시 작성중 ..."):
        result = chat_model.invoke(subject + "에 대한 시를 써줘")
        st.write(result.content)
