    // 구글 시트 웹 앱 주소 (이 파일은 누구나 볼 수 있으니 이름이나 학번은 저장하지 않는다)
    const SHEET_URL = "https://script.google.com/macros/s/내_웹앱_ID/exec";

    // 시트와 주고받는 함수. 연결하지 못하면 화면 맨 위에 빨간 글씨로 알려 준다
    //   저장: await callSheet({ date: 급식 날짜 여덟 자리, menu: 메뉴 이름 })
    //   읽기: (await callSheet({ date: 급식 날짜 여덟 자리 })).counts  →  { 메뉴 이름: 하트 수 }
    async function callSheet(values) {
      const notice = document.getElementById("sheetNotice") || document.createElement("p");
      notice.id = "sheetNotice";
      notice.style = "color: #c00; background: #fff; position: sticky; top: 0; margin: 0;";
      document.body.prepend(notice);
      if (values.menu) { notice.textContent = ""; document.body.inert = true; }   // 저장하는 동안 두 번 눌리지 않게 잠근다
      let result;
      try {
        result = await (await fetch(SHEET_URL + "?" + new URLSearchParams(values))).json();
      } catch (e) {
        result = { ok: false, error: "시트에 연결하지 못했습니다. SHEET_URL과 웹 앱 권한(모든 사용자)을 확인하세요." };
      }
      if (values.menu) document.body.inert = false;
      if (!result.ok) notice.textContent = "⚠️ " + result.error;
      return { counts: {}, ...result };
    }
