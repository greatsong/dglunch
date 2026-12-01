import re
from collections import Counter
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st

st.title("🥇 최근 4주 동안 자주 나온 메뉴")

URL = "https://open.neis.go.kr/hub/mealServiceDietInfo"
now = datetime.now(ZoneInfo("Asia/Seoul"))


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
    data = requests.get(URL, params=params, timeout=10).json()
    if "mealServiceDietInfo" not in data:
        return {}
    meals = {}
    for row in data["mealServiceDietInfo"][1]["row"]:
        dishes = [re.sub(r"\s*\([0-9.\s]+\)", "", d).strip() for d in row["DDISH_NM"].split("<br/>") if d.strip()]
        meals[row["MLSV_YMD"]] = dishes
    return meals


# 인증키 없이는 한 번에 5일치까지만 오므로 1주씩 4번 나누어 받는다
meals = {}
for week in range(4):
    end = now - timedelta(days=7 * week)
    start = end - timedelta(days=6)
    meals.update(get_meals(start.strftime("%Y%m%d"), end.strftime("%Y%m%d")))

# 같은 날 같은 메뉴는 하루로 센다
count = Counter(dish for dishes in meals.values() for dish in set(dishes))
top = pd.DataFrame(count.most_common(10), columns=["메뉴", "나온 날"])

st.metric("급식이 있었던 날", f"{len(meals)}일")
st.bar_chart(top, x="메뉴", y="나온 날", horizontal=True)

favorite = st.selectbox("메뉴를 고르면 며칠 나왔는지 보여 줍니다", sorted(count))
st.write(f"{favorite}: 최근 4주 중 {count[favorite]}일")
