// 1차시: 투표 주소 QR
(function () {
  // 투표 주소 QR
  document.querySelectorAll('[data-qr]').forEach(function (el) {
    if (window.QRCode) new QRCode(el, { text: el.getAttribute('data-qr'), width: 150, height: 150, correctLevel: QRCode.CorrectLevel.M });
  });

  // 당곡고 이번 주(월~금) 급식 요청 주소 (한국 시간, 인증키 없이 5일치)
  var link = document.getElementById('weekLink');
  if (link) {
    var p2 = function (n) { return (n < 10 ? '0' : '') + n; };
    var ymd = function (ms) { var d = new Date(ms + 9 * 3600000); return d.getUTCFullYear() + p2(d.getUTCMonth() + 1) + p2(d.getUTCDate()); };
    var now = Date.now(), wd = new Date(now + 9 * 3600000).getUTCDay(), mon = now - ((wd + 6) % 7) * 86400000;
    link.href = 'https://open.neis.go.kr/hub/mealServiceDietInfo?Type=json&ATPT_OFCDC_SC_CODE=B10&SD_SCHUL_CODE=7010073&MMEAL_SC_CODE=2&MLSV_FROM_YMD=' + ymd(mon) + '&MLSV_TO_YMD=' + ymd(mon + 4 * 86400000);
  }
})();
