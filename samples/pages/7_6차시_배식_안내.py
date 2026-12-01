from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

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
