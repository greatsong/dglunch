// 두근두근 급식실 · 내 투표 저장소 (구글 시트의 Apps Script에 붙여 넣는다)
const VOTE = '투표';
const CODE = '참가코드';

function sheet_(name, header) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(header);
  }
  return sh;
}

function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data)).setMimeType(ContentService.MimeType.JSON);
}

// 처음 한 번 실행한다: 참가 코드 30개를 '참가코드' 시트에 만든다(이름·학번은 저장하지 않는다)
function makeCodes() {
  const sh = sheet_(CODE, ['참가 코드']);
  const letters = 'BCDFGHJKLMNPQRSTVWXZ';
  for (let i = 0; i < 30; i++) {
    let code = '';
    for (let j = 0; j < 4; j++) code += letters[Math.floor(Math.random() * letters.length)];
    sh.appendRow([code]);
  }
}

// 읽기: ?date=20261201 이면 그날 메뉴별 하트 수
function doGet(e) {
  const day = (e && e.parameter && e.parameter.date) || '';
  const rows = sheet_(VOTE, ['시각', '날짜', '메뉴', '참가 코드']).getDataRange().getValues().slice(1);
  const counts = {};
  rows.forEach(function (r) {
    if (!day || String(r[1]) === day) counts[r[2]] = (counts[r[2]] || 0) + 1;
  });
  return json_({ ok: true, counts: counts });
}

// 쓰기: {"date": "20261201", "menu": "제육볶음", "code": "BKQT"}
function doPost(e) {
  const body = JSON.parse(e.postData.contents);
  const day = String(body.date || '');
  const menu = String(body.menu || '');
  const code = String(body.code || '').trim().toUpperCase();
  const codes = sheet_(CODE, ['참가 코드']).getDataRange().getValues().slice(1).map(function (r) { return String(r[0]); });
  if (codes.indexOf(code) < 0) return json_({ ok: false, error: '없는 참가 코드입니다.' });
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sh = sheet_(VOTE, ['시각', '날짜', '메뉴', '참가 코드']);
    const used = sh.getDataRange().getValues().slice(1).some(function (r) { return String(r[1]) === day && String(r[3]) === code; });
    if (used) return json_({ ok: false, error: '이 참가 코드는 오늘 이미 투표했습니다.' });
    sh.appendRow([new Date(), day, menu, code]);
    return json_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}
