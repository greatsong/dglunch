import re
from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st

# 구글 시트 웹 앱 주소 (Streamlit Secrets에서 불러오기)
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
NEIS = "https://open.neis.go.kr/hub/mealServiceDietInfo"
today = datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y%m%d")


@st.cache_data(ttl=3600)
def get_menus(day):
    params = {"Type": "json", "ATPT_OFCDC_SC_CODE": "B10", "SD_SCHUL_CODE": "7010073", "MMEAL_SC_CODE": "2", "MLSV_YMD": day}
    data = requests.get(NEIS, params=params, timeout=10).json()
    if "mealServiceDietInfo" not in data:
        return []
    text = data["mealServiceDietInfo"][1]["row"][0]["DDISH_NM"]
    return [re.sub(r"\([0-9.\s]*\)", "", item).strip() for item in text.split("<br/>") if item.strip()]


def get_hearts(day):
    # 날짜만 붙여 보내면 시트가 메뉴별 하트 수를 돌려준다
    return requests.get(SHEET_URL, params={"date": day}, timeout=10).json()["counts"]


st.title("🍱 두근두근 급식실")
menus = get_menus(today)

if not menus:
    st.info("오늘은 급식이 없습니다.")
else:
    st.write("좋아하는 메뉴에 하트를 눌러 주세요. 하트는 구글 시트에 저장됩니다.")
    hearts = get_hearts(today)
    for menu in menus:
        left, right = st.columns([3, 1])
        left.write(menu)
        if right.button(f"❤️ {hearts.get(menu, 0)}", key=menu):
            # 날짜와 메뉴를 붙여 보내면 시트에 한 줄 저장된다
            result = requests.get(SHEET_URL, params={"date": today, "menu": menu}, timeout=10).json()
            if result.get("ok"):
                st.rerun()
            else:
                st.error("저장하지 못했습니다.")

    st.subheader("오늘의 하트 순위")
    if hearts:
        df = pd.DataFrame(hearts.items(), columns=["메뉴", "하트"]).sort_values("하트", ascending=False)
        st.bar_chart(df, x="메뉴", y="하트", horizontal=True)
    else:
        st.write("아직 하트가 없습니다.")
