import re
from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

NEIS = "https://open.neis.go.kr/hub/mealServiceDietInfo"


@st.cache_data(ttl=3600)
def get_menus(day):
    params = {"Type": "json", "ATPT_OFCDC_SC_CODE": "B10", "SD_SCHUL_CODE": "7010073", "MMEAL_SC_CODE": "2", "MLSV_YMD": day}
    data = requests.get(NEIS, params=params, timeout=10).json()
    if "mealServiceDietInfo" not in data:
        return []
    text = data["mealServiceDietInfo"][1]["row"][0]["DDISH_NM"]
    return [re.sub(r"\([0-9.\s]*\)", "", item).strip() for item in text.split("<br/>") if item.strip()]


st.title("내일 뭐 먹지?")
st.write("쉬는 시간에 다음 급식을 미리 확인하는 학생을 위한 앱입니다.")
day = st.date_input("날짜", value=None)
if st.button("메뉴 보기"):
    if day is None:
        st.warning("날짜를 먼저 골라 주세요.")
    else:
        menus = get_menus(day.strftime("%Y%m%d"))
        if menus:
            for menu in menus:
                st.write(f"- {menu}")
        else:
            st.info("이날은 급식 정보가 없습니다.")
