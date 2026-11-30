// 1차시: 투표 QR, 오늘 메뉴(나이스) → 프롬프트·기준 코드 자동 채우기
(function () {
  // 투표 주소 QR
  document.querySelectorAll('[data-qr]').forEach(function (el) {
    if (window.QRCode) new QRCode(el, { text: el.getAttribute('data-qr'), width: 150, height: 150, correctLevel: QRCode.CorrectLevel.M });
  });

  var OFFICE = 'B10', SCHOOL = '7010073';   // 서울특별시교육청 · 당곡고등학교
  var IMG_BASE = 'https://greatsong.github.io/screens/';
  // 나이스를 불러오지 못할 때 사용하는 예시(2026년 12월 1일 중식)
  var FALLBACK = { ymd: '20261201', menus: ['친환경칼슘기장밥', '아욱된장국', '부추무침', '제육볶음', '도넛치즈링', '두부구이&양념장', '배추김치'] };

  function p2(n) { return (n < 10 ? '0' : '') + n; }
  function ymd(ms) { var d = new Date(ms + 9 * 3600000); return d.getUTCFullYear() + p2(d.getUTCMonth() + 1) + p2(d.getUTCDate()); }
  function label(k) {
    var wd = ['일', '월', '화', '수', '목', '금', '토'][new Date(Date.UTC(+k.slice(0, 4), +k.slice(4, 6) - 1, +k.slice(6, 8))).getUTCDay()];
    return (+k.slice(4, 6)) + '월 ' + (+k.slice(6, 8)) + '일(' + wd + ')';
  }
  function clean(x) { return x.replace(/\(\s*[\d.\s]+\s*\)/g, '').replace(/[*#+@]/g, '').replace(/\s+/g, ' ').trim(); }
  function imgUrl(name) { return window.MEAL ? IMG_BASE + window.MEAL.src(name) : IMG_BASE + 'meal/dish.webp'; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function render(day, note) {
    var menus = day.menus, k = day.ymd, today = ymd(Date.now());
    document.getElementById('menuWhen').textContent =
      (k === today ? '오늘 ' : '') + label(k) + ' 점심 메뉴' + (note ? ' · ' + note : '');
    document.getElementById('menuGrid').innerHTML = menus.map(function (m) {
      return '<div><img src="' + esc(imgUrl(m)) + '" alt="" loading="lazy">' + esc(m) + '</div>';
    }).join('');

    document.getElementById('prompt1').textContent =
      '파이썬 Streamlit으로 app.py를 만들어 줘.\n' +
      '제목은 ‘두근두근 급식실’이야.\n' +
      '오늘 점심 메뉴는 다음과 같아.\n' + menus.map(function (m) { return '- ' + m; }).join('\n') + '\n' +
      '메뉴 이름을 글자로 한 줄씩 보여 주고, 메뉴마다 하트 버튼을 달아 줘.\n' +
      '버튼을 누르면 그 메뉴의 하트 수가 1씩 올라가고, 버튼에 하트 수가 보이게 해 줘.\n' +
      'requirements.txt에 들어갈 내용도 알려 줘.';

    var py = menus.map(function (m) { return JSON.stringify(m); });
    document.getElementById('code1').textContent =
      'import streamlit as st\n\n' +
      'st.title("두근두근 급식실")\n' +
      'st.write("오늘 점심에서 좋아하는 메뉴에 하트를 눌러 주세요.")\n\n' +
      'menus = [' + py.join(', ') + ']\n\n' +
      'if "hearts" not in st.session_state:\n' +
      '    st.session_state.hearts = {menu: 0 for menu in menus}\n\n' +
      'for menu in menus:\n' +
      '    left, right = st.columns([3, 1])\n' +
      '    left.write(menu)\n' +
      '    if right.button(f"❤️ {st.session_state.hearts[menu]}", key=menu):\n' +
      '        st.session_state.hearts[menu] += 1\n' +
      '        st.rerun()';

    document.getElementById('prompt2').textContent =
      '방금 만든 app.py에서 메뉴 이름 왼쪽에 메뉴 그림을 보여 줘.\n' +
      '메뉴별 그림 주소는 아래와 같아. 하트 버튼은 그대로 두고, 고친 app.py 전체를 보여 줘.\n\n' +
      menus.map(function (m) { return m + ': ' + imgUrl(m); }).join('\n');

    document.getElementById('code2').textContent =
      'import streamlit as st\n\n' +
      'st.title("두근두근 급식실")\n' +
      'st.write("오늘 점심에서 좋아하는 메뉴에 하트를 눌러 주세요.")\n\n' +
      'menus = {\n' + menus.map(function (m) { return '    ' + JSON.stringify(m) + ': ' + JSON.stringify(imgUrl(m)) + ','; }).join('\n') + '\n}\n\n' +
      'if "hearts" not in st.session_state:\n' +
      '    st.session_state.hearts = {menu: 0 for menu in menus}\n\n' +
      'for menu, image in menus.items():\n' +
      '    pic, name, heart = st.columns([1, 2, 1])\n' +
      '    pic.image(image, width=80)\n' +
      '    name.write(menu)\n' +
      '    if heart.button(f"❤️ {st.session_state.hearts[menu]}", key=menu):\n' +
      '        st.session_state.hearts[menu] += 1\n' +
      '        st.rerun()';
  }

  // 오늘부터 열흘 안에서 가장 가까운 급식일을 찾는다(주말·방학이면 다음 급식일)
  var from = ymd(Date.now()), to = ymd(Date.now() + 10 * 86400000);
  fetch('https://open.neis.go.kr/hub/mealServiceDietInfo?Type=json&pIndex=1&pSize=5&ATPT_OFCDC_SC_CODE=' + OFFICE +
        '&SD_SCHUL_CODE=' + SCHOOL + '&MMEAL_SC_CODE=2&MLSV_FROM_YMD=' + from + '&MLSV_TO_YMD=' + to)
    .then(function (r) { return r.json(); })
    .then(function (d) {
      var rows = (d.mealServiceDietInfo && d.mealServiceDietInfo[1] && d.mealServiceDietInfo[1].row) || [];
      rows.sort(function (a, b) { return a.MLSV_YMD < b.MLSV_YMD ? -1 : 1; });
      if (!rows.length) throw new Error('no meal');
      var r = rows[0];
      render({ ymd: r.MLSV_YMD, menus: String(r.DDISH_NM).split(/<br\s*\/?>/i).map(clean).filter(Boolean) },
             r.MLSV_YMD === from ? '' : '오늘은 급식이 없어 다음 급식일 메뉴');
    })
    .catch(function () { render(FALLBACK, '나이스에 연결하지 못해 예시 메뉴'); });
})();
