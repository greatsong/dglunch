from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

SHEET_URL = "https://script.google.com/macros/s/내_웹앱_ID/exec"  # 4차시에 복사한 웹 앱 URL로 바꾼다
today = datetime.now(timezone(timedelta(hours=9))).strftime("%Y%m%d")

st.title("오늘은 얼마나 담을까?")
dish = st.selectbox("반찬", ["버섯잡채", "시금치나물", "제육볶음"])
mode = st.radio("이 반찬은 누가 담나요?", ["직접 담기", "배식받기"], index=None, horizontal=True)

if mode == "직접 담기":
    st.info(f"{dish}: 처음이면 집게로 한 번 담아 보세요. 더 먹고 싶으면 다시 와도 됩니다.")
elif mode == "배식받기":
    amount = st.radio("원하는 양", ["조금", "보통", "건너뛰기", "기억 안 남"], index=None, horizontal=True)
    code = st.text_input("참가 코드")
    if st.button("제출", type="primary"):
        if amount is None:
            st.warning("원하는 양을 골라 주세요.")
        elif not code:
            st.warning("참가 코드를 넣어 주세요.")
        else:
            answer = f"{dish}|{amount}"
            result = requests.get(SHEET_URL, params={"date": today, "menu": answer, "code": code}, timeout=10).json()
            if result["ok"]:
                st.success("응답을 저장했습니다.")
            else:
                st.error(result["error"])
else:
    st.write("담는 방식을 먼저 고르세요.")
