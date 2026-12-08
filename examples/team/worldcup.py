import random
from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

VOTES = "https://script.google.com/macros/s/AKfycbzB-wjnRBZgbcumLMfQlc3-EZVv7LXr-rKBPY5QzJSf63OKr4Xlc0-5SAL2iQnmo8fJuA/exec?api=votes"
SHEET_URL = "https://script.google.com/macros/s/내_웹앱_ID/exec"  # 4차시에 복사한 웹 앱 URL로 바꾼다
today = datetime.now(timezone(timedelta(hours=9))).strftime("%Y%m%d")


@st.cache_data(ttl=3600)
def get_candidates():
    best = requests.get(VOTES, timeout=10).json()["best"]["list"]
    return [item["k"] for item in best[:8]]


st.title("반찬 월드컵")
st.write("다시 먹고 싶은 반찬을 둘 중 하나씩 고르세요. 마지막에 확정한 우승 반찬만 한 표로 셉니다.")

if "round" not in st.session_state:
    menus = get_candidates()
    random.shuffle(menus)
    st.session_state.round = menus
    st.session_state.winners = []
    st.session_state.done = False

current = st.session_state.round
if len(current) == 1:
    champion = current[0]
    st.subheader(f"내가 고른 우승 반찬: {champion}")
    code = st.text_input("참가 코드")
    if st.session_state.done:
        st.success("우승표를 저장했습니다.")
    elif st.button("우승 반찬 확정", type="primary"):
        if not code:
            st.warning("참가 코드를 넣어 주세요.")
        else:
            result = requests.get(SHEET_URL, params={"date": today, "menu": champion, "code": code}, timeout=10).json()
            if result["ok"]:
                st.session_state.done = True
                st.rerun()
            else:
                st.error(result["error"])
else:
    stage = {8: "8강", 4: "4강", 2: "결승"}[len(current)]
    match = len(st.session_state.winners)
    left_menu, right_menu = current[2 * match], current[2 * match + 1]
    st.subheader(f"{stage} {match + 1}경기")
    left, right = st.columns(2)
    for col, menu in ((left, left_menu), (right, right_menu)):
        if col.button(menu, key=f"{stage}-{match}-{menu}", width="stretch"):
            st.session_state.winners.append(menu)
            if len(st.session_state.winners) == len(current) // 2:
                st.session_state.round = st.session_state.winners
                st.session_state.winners = []
            st.rerun()

if st.button("처음부터 다시"):
    for key in ("round", "winners", "done"):
        st.session_state.pop(key, None)
    st.rerun()
