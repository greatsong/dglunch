import random
from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

VOTES = "https://script.google.com/macros/s/AKfycbzB-wjnRBZgbcumLMfQlc3-EZVv7LXr-rKBPY5QzJSf63OKr4Xlc0-5SAL2iQnmo8fJuA/exec?api=votes"
SHEET_URL = ""  # 샘플: 실제 앱에서는 st.secrets["SHEET_URL"]
if not SHEET_URL:
    # 샘플 전용: 시트 대신 이 브라우저 안에 저장한다(새로고침하면 사라짐). 실제 앱에는 이 부분이 없다
    st.caption("샘플 화면입니다. 실제 앱은 구글 시트에 저장하지만, 이 샘플은 브라우저 안에만 저장합니다.")
    SHEET_URL = "demo://sheet"
    _real_get = requests.get
    class _Res:
        def __init__(self, data): self._d = data
        def json(self): return self._d
    def _fake_get(url, params=None, **kw):
        if url != "demo://sheet":
            return _real_get(url, params=params, **kw)
        rows = st.session_state.setdefault("_demo_rows", [])
        p = params or {}
        if p.get("menu"):
            code = str(p.get("code", "")).strip().upper()
            if "code" in p and any(r[0] == p.get("date") and r[2] == code for r in rows):
                return _Res({"ok": False, "error": "이 참가 코드는 오늘 이미 투표했습니다."})
            rows.append((p.get("date"), p["menu"], code))
            return _Res({"ok": True})
        counts = {}
        for d, m, c in rows:
            if not p.get("date") or d == p["date"]:
                counts[m] = counts.get(m, 0) + 1
        return _Res({"ok": True, "counts": counts})
    requests.get = _fake_get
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
