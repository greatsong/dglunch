import re
from collections import Counter
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests
import streamlit as st

NEIS = "https://open.neis.go.kr/hub/mealServiceDietInfo"
VOTES = "https://script.google.com/macros/s/AKfycbzB-wjnRBZgbcumLMfQlc3-EZVv7LXr-rKBPY5QzJSf63OKr4Xlc0-5SAL2iQnmo8fJuA/exec?api=votes"
KST = timezone(timedelta(hours=9))
now = datetime.now(KST)
today = now.strftime("%Y%m%d")


def clean(text):
    menus = []
    for item in text.split("<br/>"):
        name = re.sub(r"\([0-9.\s]*\)", "", item).strip()
        if name:
            menus.append(name)
    return menus


@st.cache_data(ttl=3600)
def get_meals(start, end):
    params = {
        "Type": "json",
        "ATPT_OFCDC_SC_CODE": "B10",
        "SD_SCHUL_CODE": "7010073",
        "MMEAL_SC_CODE": "2",
        "MLSV_FROM_YMD": start,
        "MLSV_TO_YMD": end,
    }
    data = requests.get(NEIS, params=params, timeout=10).json()
    if "mealServiceDietInfo" not in data:
        return {}
    return {row["MLSV_YMD"]: clean(row["DDISH_NM"]) for row in data["mealServiceDietInfo"][1]["row"]}


@st.cache_data(ttl=30)
def get_votes():
    return requests.get(VOTES, timeout=10).json()


st.title("두근두근 급식실")

# 1. 오늘 메뉴와 하트 버튼 (투표는 내 구글 시트에 저장)
SHEET_URL = st.secrets["SHEET_URL"]


@st.cache_data(ttl=10)
def get_my_hearts(day):
    return requests.get(SHEET_URL, params={"date": day}, timeout=10).json()["counts"]


menus = get_meals(today, today).get(today, [])
if not menus:
    st.info("오늘은 급식이 없습니다.")
else:
    st.write("참가 코드를 넣고 좋아하는 메뉴 하나에 하트를 눌러 주세요. 하루에 한 번만 투표할 수 있습니다.")
    code = st.text_input("참가 코드")
    hearts = get_my_hearts(today)
    for menu in menus:
        left, right = st.columns([3, 1])
        left.write(menu)
        if right.button(f"❤️ {hearts.get(menu, 0)}", key=menu):
            if not code:
                st.warning("참가 코드를 먼저 넣어 주세요.")
            else:
                result = requests.post(SHEET_URL, json={"date": today, "menu": menu, "code": code}, timeout=10).json()
                if result["ok"]:
                    get_my_hearts.clear()
                    st.rerun()
                else:
                    st.error(result["error"])

# 2. 우리 학교 하트 대시보드
votes = get_votes()
st.header("우리 학교 하트")
today_hearts = votes["days"].get(today, {})
if today_hearts:
    df = pd.DataFrame(today_hearts.items(), columns=["메뉴", "하트"]).sort_values("하트", ascending=False)
    st.bar_chart(df, x="메뉴", y="하트", horizontal=True)
else:
    st.info("오늘은 아직 하트가 없습니다.")
st.subheader("역대 인기 메뉴 TOP 10")
best = pd.DataFrame(votes["best"]["list"]).rename(columns={"k": "메뉴", "n": "하트"}).head(10)
st.bar_chart(best, x="메뉴", y="하트", horizontal=True)

# 3. 최근 4주 동안 자주 나온 메뉴
st.header("최근 4주 동안 자주 나온 메뉴")
meals = {}
for week in range(4):
    end = now - timedelta(days=7 * week)
    start = end - timedelta(days=6)
    meals.update(get_meals(start.strftime("%Y%m%d"), end.strftime("%Y%m%d")))
count = Counter(menu for day_menus in meals.values() for menu in set(day_menus))
top = pd.DataFrame(count.most_common(10), columns=["메뉴", "나온 날"])
st.caption(f"급식이 있었던 날 {len(meals)}일")
st.bar_chart(top, x="메뉴", y="나온 날", horizontal=True)
favorite = st.selectbox("내가 좋아하는 메뉴", sorted(count))
st.write(f"{favorite}: 최근 4주 중 {count[favorite]}일 나왔습니다.")
