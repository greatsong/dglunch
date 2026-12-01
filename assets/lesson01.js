// 1차시: 투표 주소 QR
(function () {
  // 투표 주소 QR
  document.querySelectorAll('[data-qr]').forEach(function (el) {
    if (window.QRCode) new QRCode(el, { text: el.getAttribute('data-qr'), width: 150, height: 150, correctLevel: QRCode.CorrectLevel.M });
  });

})();
