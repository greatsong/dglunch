import streamlit as st

st.title("두근두근 급식실")
st.write("오늘 점심에서 좋아하는 메뉴에 하트를 눌러 주세요.")

menus = ["친환경칼슘기장밥", "아욱된장국", "부추무침", "제육볶음", "도넛치즈링", "두부구이&양념장", "배추김치"]

if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}

for menu in menus:
    left, right = st.columns([3, 1])
    left.write(menu)
    if right.button(f"❤️ {st.session_state.hearts[menu]}", key=menu):
        st.session_state.hearts[menu] += 1
        st.rerun()
