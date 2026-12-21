// 4 · 6차시: 웹 앱 URL 점검기. 학생 앱과 똑같은 방식(fetch GET)으로 시트에 써 보고 읽어 본 뒤,
// 성공하면 이 페이지의 프롬프트와 코드에 있는 자리 표시(내_웹앱_ID)를 그 주소로 바꿔 넣는다.
(function () {
  var input = document.getElementById('sheetUrl'), button = document.getElementById('sheetCheck'), out = document.getElementById('sheetResult');
  if (!input) return;
  var HOLDER = 'https://script.google.com/macros/s/내_웹앱_ID/exec';
  var DATE = '20260101', MENU = '연결시험';
  var originals = [].map.call(document.querySelectorAll('.codewrap pre'), function (pre) { return [pre, pre.textContent]; });

  function show(good, text) { out.className = good ? 'ok' : 'callout err'; out.textContent = (good ? '✓ ' : '') + text; }
  function call(url, values) {
    return fetch(url + '?' + new URLSearchParams(values)).then(function (r) { return r.text(); }).then(function (t) {
      try { return JSON.parse(t); } catch (e) { throw new Error('html'); }
    });
  }
  // 주소 모양만 보고 알 수 있는 실수
  function shape(url) {
    if (!url) return '웹 앱 URL을 붙여 넣으세요.';
    if (/docs\.google\.com/.test(url)) return '구글 시트 주소입니다. Apps Script의 배포 창에 나온 웹 앱 URL을 복사하세요.';
    if (/\/(edit|projects)/.test(url)) return 'Apps Script 편집 화면 주소입니다. 배포 → 배포 관리에서 웹 앱 URL을 복사하세요.';
    if (/^AKfycb/.test(url)) return '배포 ID입니다. 그 아래에 있는 웹 앱 URL(https://로 시작)을 복사하세요.';
    if (/\/dev$/.test(url)) return '/dev로 끝나는 시험용 주소입니다. 배포 → 배포 관리에서 /exec로 끝나는 URL을 복사하세요.';
    if (!/^https:\/\/script\.google\.com\/.+\/exec$/.test(url)) return 'https://script.google.com으로 시작해 /exec로 끝나야 합니다. 주소가 잘리지 않았는지 보세요.';
    return '';
  }

  button.addEventListener('click', function () {
    var url = input.value.replace(/[\s"'“”]/g, '').replace(/[?#].*$/, '');
    input.value = url;
    var bad = shape(url);
    if (bad) { show(false, bad); return; }
    button.disabled = true;
    out.className = 'mini-note'; out.textContent = '시트에 시험으로 한 줄을 써 보는 중입니다…';
    var before;
    call(url, { date: DATE }).then(function (r) {
      before = (r.counts && r.counts[MENU]) || 0;
      return call(url, { date: DATE, menu: MENU });
    }).then(function (r) {
      if (!r.ok && /참가 ?코드/.test(r.error || '')) {   // 6차시 Code.gs: 코드 없이 보내면 거절하는 것이 정상
        if (/비어/.test(r.error)) throw new Error('codes');
        return true;
      }
      if (!r.ok) throw new Error('say:' + r.error);
      if (input.dataset.need === 'code') throw new Error('v1');     // 6차시인데 참가 코드 없이도 저장됐다 = 4차시 코드
      return call(url, { date: DATE }).then(function (r2) {
        if (((r2.counts || {})[MENU] || 0) <= before) throw new Error('count');
        return true;
      });
    }).then(function () {
      originals.forEach(function (o) { o[0].textContent = o[1].split(HOLDER).join(url); });
      show(true, '시트와 연결됐습니다. 아래 프롬프트와 코드에 내 주소를 넣어 두었습니다.');
    }).catch(function (e) {
      var m = String(e.message);
      if (m === 'v1') show(false, '4차시 코드가 들어 있습니다. 위의 Code.gs(참가 코드 포함)로 바꾸고 새 버전으로 배포하세요.');
      else if (m === 'codes') show(false, '참가코드 탭이 비어 있습니다. Apps Script에서 함수 makeCodes를 골라 실행한 뒤 다시 점검하세요.');
      else if (m === 'count') show(false, '저장은 됐는데 읽은 값이 늘지 않았습니다. Code.gs를 교재 코드로 다시 바꾸고 새 버전으로 배포하세요.');
      else if (m.indexOf('say:') === 0) show(false, '시트가 받지 않았습니다: ' + m.slice(4));
      else show(false, '시트에 연결하지 못했습니다. ① 액세스 권한이 ‘모든 사용자’인지(‘Google 계정이 있는 모든 사용자’는 안 됩니다) ② Code.gs를 저장한 뒤 배포했는지 ③ 주소를 끝까지 복사했는지 차례로 보세요. 권한은 배포 → 배포 관리 → 연필(편집)에서 고치고, 버전을 ‘새 버전’으로 골라 배포합니다.');
    }).then(function () { button.disabled = false; });
  });
})();
