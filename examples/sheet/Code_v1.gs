// 두근두근 급식실 · 투표 저장소 (시트 1행 머리글: 시각 | 날짜 | 메뉴)
function doGet(e) {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  const p = (e && e.parameter) || {};             // 실행(▶)을 눌러도 오류가 나지 않는다
  if (p.menu) {                                  // 메뉴가 붙어 오면 → 한 줄 저장
    // 웹 앱 주소는 앱 코드에 보이므로, 날짜(여덟 자리)와 짧은 메뉴 이름만 받는다
    if (!/^\d{8}$/.test(p.date || "") || String(p.menu).length > 100) return json_({ ok: false, error: "날짜나 메뉴 형식이 맞지 않습니다." });
    const now = Utilities.formatDate(new Date(), "Asia/Seoul", "yyyy-MM-dd HH:mm:ss");
    sh.appendRow(["'" + now, "'" + p.date, "'" + p.menu]);   // 작은따옴표 = 글자 그대로 저장
    return json_({ ok: true });
  }
  const counts = {};                             // 안 붙어 오면 → 메뉴별 하트 수 돌려주기
  sh.getDataRange().getValues().forEach(function (r) {
    if (!/^\d{8}$/.test(String(r[1]))) return;    // 머리글처럼 날짜가 아닌 줄은 세지 않는다
    if (!p.date || String(r[1]) === p.date) counts[r[2]] = (counts[r[2]] || 0) + 1;
  });
  return json_({ ok: true, counts: counts });
}

function json_(data) {
  return ContentService.createTextOutput(JSON.stringify(data)).setMimeType(ContentService.MimeType.JSON);
}
