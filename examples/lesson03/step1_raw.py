import streamlit as st
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

st.title("🍱 나이스 급식 원본 JSON 보기")

# 한국 시간 기준 오늘 날짜를 여덟 자리(예: 20261201)로 만들기
# (배포 서버의 시계는 한국 시간이 아니므로 Asia/Seoul을 지정한다)
today = datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y%m%d")

url = "https://open.neis.go.kr/hub/mealServiceDietInfo"
params = {
    "Type": "json",
    "ATPT_OFCDC_SC_CODE": "B10",   # 서울특별시교육청
    "SD_SCHUL_CODE": "7010073",    # 당곡고등학교
    "MMEAL_SC_CODE": "2",          # 중식
    "MLSV_YMD": today,
}
response = requests.get(url, params=params)
st.write("상태코드:", response.status_code)
st.json(response.json())           # 응답 JSON을 접었다 펼 수 있게 표시
