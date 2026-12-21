// 두근두근 급식실 · 투표 저장소 + 참가 코드 (시트 1행 머리글: 시각 | 날짜 | 메뉴 | 참가 코드)
function doGet(e) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheets()[0];
  const p = (e && e.parameter) || {};             // 실행(▶)을 눌러도 오류가 나지 않는다
  if (p.menu) {                                  // 저장: 참가 코드마다 하루 한 번
    if (!/^\d{8}$/.test(p.date || "") || String(p.menu).length > 100) return json_({ ok: false, error: "날짜나 메뉴 형식이 맞지 않습니다." });
    const code = String(p.code || '').trim().toUpperCase();
    const codeSheet = ss.getSheetByName('참가코드');
    const codes = codeSheet ? codeSheet.getDataRange().getValues().map(function (r) { return String(r[0]).trim(); }).filter(String) : [];
    if (!codes.length) return json_({ ok: false, error: '참가코드 탭이 비어 있습니다. Apps Script에서 makeCodes를 실행하세요.' });
    if (codes.indexOf(code) < 0) return json_({ ok: false, error: '없는 참가 코드입니다.' });
    const lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      const used = sh.getDataRange().getValues().some(function (r) { return String(r[1]) === p.date && String(r[3]) === code; });
      if (used) return json_({ ok: false, error: '이 참가 코드는 오늘 이미 투표했습니다.' });
      const now = Utilities.formatDate(new Date(), "Asia/Seoul", "yyyy-MM-dd HH:mm:ss");
      sh.appendRow(["'" + now, "'" + p.date, "'" + p.menu, code]);
      return json_({ ok: true });
    } finally {
      lock.releaseLock();
    }
  }
  const counts = {};
  sh.getDataRange().getValues().forEach(function (r) {
    if (!/^\d{8}$/.test(String(r[1]))) return;    // 머리글처럼 날짜가 아닌 줄은 세지 않는다
    if (!p.date || String(r[1]) === p.date) counts[r[2]] = (counts[r[2]] || 0) + 1;
  });
  return json_({ ok: true, counts: counts });
}

// 편집기에서 한 번 실행: '참가코드' 탭에 네 글자 코드 30개 (이름·학번은 저장하지 않는다)
function makeCodes() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName('참가코드') || ss.insertSheet('참가코드');
  const letters = 'BCDFGHJKLMNPQRSTVWXZ';
  for (let i = 0; i < 30; i++) {
    let code = '';
    for (let j = 0; j < 4; j++) code += letters[Math.floor(Math.random() * letters.length)];
    sh.appendRow([code]);
  }
}

function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data)).setMimeType(ContentService.MimeType.JSON);
}
