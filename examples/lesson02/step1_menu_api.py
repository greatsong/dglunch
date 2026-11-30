import re
from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

NEIS = "https://open.neis.go.kr/hub/mealServiceDietInfo"
KST = timezone(timedelta(hours=9))
today = datetime.now(KST).strftime("%Y%m%d")


@st.cache_data(ttl=3600)
def get_menus(day):
    params = {
        "Type": "json",
        "ATPT_OFCDC_SC_CODE": "B10",
        "SD_SCHUL_CODE": "7010073",
        "MMEAL_SC_CODE": "2",
        "MLSV_YMD": day,
    }
    data = requests.get(NEIS, params=params, timeout=10).json()
    if "mealServiceDietInfo" not in data:
        return []
    text = data["mealServiceDietInfo"][1]["row"][0]["DDISH_NM"]
    menus = []
    for item in text.split("<br/>"):
        name = re.sub(r"\([0-9.\s]*\)", "", item).strip()
        if name:
            menus.append(name)
    return menus


st.title("두근두근 급식실")
menus = get_menus(today)

if not menus:
    st.info("오늘은 급식이 없습니다.")
else:
    st.write("오늘 점심에서 좋아하는 메뉴에 하트를 눌러 주세요.")
    if "hearts" not in st.session_state:
        st.session_state.hearts = {}
    for menu in menus:
        st.session_state.hearts.setdefault(menu, 0)
        left, right = st.columns([3, 1])
        left.write(menu)
        if right.button(f"❤️ {st.session_state.hearts[menu]}", key=menu):
            st.session_state.hearts[menu] += 1
            st.rerun()
