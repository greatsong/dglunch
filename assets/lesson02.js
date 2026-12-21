// 2차시: 오늘 메뉴(나이스) → 프롬프트·기준 코드 자동 채우기
(function () {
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

    var ONEFILE = '- index.html 파일 하나로 만들어 줘. HTML · CSS · 자바스크립트를 모두 이 파일 안에 넣고, 다른 파일(.js · .css · .py)은 만들지 마. 외부 라이브러리 없이, 설치나 배포 설명도 빼 줘.\n';
    var HEAD = '<!DOCTYPE html>\n<html lang="ko">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n  <title>두근두근 급식실</title>\n  <style>\n' +
      '    body { font-family: system-ui, sans-serif; max-width: 600px; margin: 24px auto; padding: 0 16px; }\n' +
      '    .row { display: flex; align-items: center; gap: 12px; padding: 8px 0; border-bottom: 1px solid #eee; }\n' +
      '    .row .name { flex: 1; }\n' +
      '    .row img { width: 80px; height: 80px; object-fit: cover; border-radius: 8px; }\n' +
      '    button { font-size: 16px; padding: 6px 14px; border-radius: 8px; border: 1px solid #ccc; background: #fff; cursor: pointer; }\n' +
      '  </style>\n</head>\n<body>\n  <h1>두근두근 급식실</h1>\n  <p>좋아하는 메뉴에 하트를 눌러 주세요.</p>\n  <div id="menus"></div>\n\n  <script>\n';

    document.getElementById('prompt1').textContent =
      '하트 투표 웹 페이지를 만들어 줘. GitHub Pages에 올릴 거야. 조건:\n' + ONEFILE +
      '- 제목은 ‘두근두근 급식실’이야.\n' +
      '- ' + label(k) + ' 점심 메뉴는 다음과 같아.\n' + menus.map(function (m) { return '  - ' + m; }).join('\n') + '\n' +
      '- 메뉴 이름을 글자로 한 줄씩 보여 주고, 메뉴마다 하트 버튼을 달아 줘.\n' +
      '- 버튼을 누르면 그 메뉴의 하트 수가 1씩 올라가고, 버튼에 하트 수가 보이게 해 줘.\n' +
      '- 한국어 라벨, 초보자용 한국어 주석. index.html 전체 코드를 한 번에 줘.';

    document.getElementById('code1').textContent = HEAD +
      '    // 오늘 점심 메뉴\n' +
      '    const menus = [' + menus.map(function (m) { return JSON.stringify(m); }).join(', ') + '];\n' +
      '    const hearts = {};   // 메뉴별 하트 수 (새로고침하면 사라진다)\n\n' +
      '    function draw() {\n' +
      '      const box = document.getElementById("menus");\n' +
      '      box.innerHTML = "";\n' +
      '      for (const menu of menus) {\n' +
      '        const row = document.createElement("div");\n' +
      '        row.className = "row";\n' +
      '        row.innerHTML = `<span class="name">${menu}</span>`;\n' +
      '        const button = document.createElement("button");\n' +
      '        button.textContent = `❤️ ${hearts[menu] || 0}`;\n' +
      '        button.onclick = () => { hearts[menu] = (hearts[menu] || 0) + 1; draw(); };\n' +
      '        row.append(button);\n' +
      '        box.append(row);\n' +
      '      }\n' +
      '    }\n' +
      '    draw();\n' +
      '  </script>\n</body>\n</html>';

    document.getElementById('prompt2').textContent =
      '좋아! 이어서 고쳐 줘.\n' +
      '- 메뉴 이름 왼쪽에 메뉴 그림을 보여 줘. 메뉴별 그림 주소는 아래와 같아.\n' +
      menus.map(function (m) { return '  - ' + m + ': ' + imgUrl(m); }).join('\n') + '\n' +
      '- 하트 버튼은 그대로 두고, 지금처럼 index.html 파일 하나로 전체 코드를 한 번에 줘.';

    document.getElementById('code2').textContent = HEAD +
      '    // 메뉴 이름: 그림 주소\n' +
      '    const menus = {\n' + menus.map(function (m) { return '      ' + JSON.stringify(m) + ': ' + JSON.stringify(imgUrl(m)) + ','; }).join('\n') + '\n    };\n' +
      '    const hearts = {};   // 메뉴별 하트 수 (새로고침하면 사라진다)\n\n' +
      '    function draw() {\n' +
      '      const box = document.getElementById("menus");\n' +
      '      box.innerHTML = "";\n' +
      '      for (const [menu, image] of Object.entries(menus)) {\n' +
      '        const row = document.createElement("div");\n' +
      '        row.className = "row";\n' +
      '        row.innerHTML = `<img src="${image}" alt="${menu}"><span class="name">${menu}</span>`;\n' +
      '        const button = document.createElement("button");\n' +
      '        button.textContent = `❤️ ${hearts[menu] || 0}`;\n' +
      '        button.onclick = () => { hearts[menu] = (hearts[menu] || 0) + 1; draw(); };\n' +
      '        row.append(button);\n' +
      '        box.append(row);\n' +
      '      }\n' +
      '    }\n' +
      '    draw();\n' +
      '  </script>\n</body>\n</html>';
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
