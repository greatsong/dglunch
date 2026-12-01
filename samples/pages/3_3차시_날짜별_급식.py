import re
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
import streamlit as st

st.title("🍱 날짜별 우리 학교 급식")

# 날짜의 기본값은 한국 시간 기준 오늘
today = datetime.now(ZoneInfo("Asia/Seoul")).date()
picked = st.date_input("날짜를 고르세요", value=today)
ymd = picked.strftime("%Y%m%d")

url = "https://open.neis.go.kr/hub/mealServiceDietInfo"
params = {
    "Type": "json",
    "ATPT_OFCDC_SC_CODE": "B10",   # 서울특별시교육청
    "SD_SCHUL_CODE": "7010073",    # 당곡고등학교
    "MMEAL_SC_CODE": "2",          # 중식
    "MLSV_YMD": ymd,
}
data = requests.get(url, params=params, timeout=10).json()

if "mealServiceDietInfo" not in data:
    result = data.get("RESULT", {})
    if result.get("CODE") == "INFO-200":
        # 주말·방학처럼 급식이 없는 날
        st.info("이날은 급식 정보가 없습니다.")
    else:
        st.error("급식 조회에 실패했습니다. " + result.get("MESSAGE", ""))
else:
    row = data["mealServiceDietInfo"][1]["row"][0]
    # 메뉴 전체가 <br/>로 이어져 온다. 메뉴별로 나누고 알레르기 번호를 지운다
    dishes = [re.sub(r"\s*\([0-9.\s]+\)", "", d).strip() for d in row["DDISH_NM"].split("<br/>") if d.strip()]
    st.metric("칼로리", row["CAL_INFO"])
    cols = st.columns(3)
    for i, dish in enumerate(dishes):
        with cols[i % 3].container(border=True):
            st.write(dish)
