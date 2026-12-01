import streamlit as st

st.title("두근두근 급식실")
st.write("오늘 점심에서 좋아하는 메뉴에 하트를 눌러 주세요.")

menus = {
    "친환경칼슘기장밥": "https://greatsong.github.io/screens/meal/d/047917cbdf.webp",
    "아욱된장국": "https://greatsong.github.io/screens/meal/d/0c74ba0dc8.webp",
    "부추무침": "https://greatsong.github.io/screens/meal/d/3cc95417c0.webp",
    "제육볶음": "https://greatsong.github.io/screens/meal/d/1292e7a1e6.webp",
    "도넛치즈링": "https://greatsong.github.io/screens/meal/d/982b96320f.webp",
    "두부구이&양념장": "https://greatsong.github.io/screens/meal/d/c445b72109.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}

for menu, image in menus.items():
    pic, name, heart = st.columns([1, 2, 1])
    pic.image(image, width=80)
    name.write(menu)
    if heart.button(f"❤️ {st.session_state.hearts[menu]}", key=menu):
        st.session_state.hearts[menu] += 1
        st.rerun()
