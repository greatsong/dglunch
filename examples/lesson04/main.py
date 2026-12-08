import re
from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st

# 구글 시트 웹 앱 주소 (앱 코드는 누구나 볼 수 있으니 시트에는 날짜 · 메뉴만 저장한다)
SHEET_URL = "https://script.google.com/macros/s/내_웹앱_ID/exec"  # 4차시에 복사한 웹 앱 URL로 바꾼다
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
