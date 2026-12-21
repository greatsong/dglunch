# 2~4차시(공통) 페이지 정의. 학생 앱은 index.html 한 파일(HTML·CSS·JS)이다(2026-12-21, 스트림릿 뺌). build_pages.py 가 불러 쓴다. snui 2026 교재(1·3·4일차)의 순서를 따른다.
ONEFILE = "- index.html 파일 하나로 만들어 줘. HTML · CSS · 자바스크립트를 모두 이 파일 안에 넣고, 다른 파일(.js · .css · .py)은 만들지 마. 외부 라이브러리 없이, 설치나 배포 설명도 빼 줘."
FETCH = "- 데이터는 자바스크립트 fetch의 GET으로만 불러와(POST는 쓰지 마). 주소에 붙이는 값은 URLSearchParams로 붙여 줘."
VOTES = "https://script.google.com/macros/s/AKfycbzB-wjnRBZgbcumLMfQlc3-EZVv7LXr-rKBPY5QzJSf63OKr4Xlc0-5SAL2iQnmo8fJuA/exec?api=votes"


def build(page, ok, note, prompt, code, sample, table, steps, ol, ul, code_of, E, NL):
    # ---------------- 2차시 · 바이브 코딩 ----------------
    fmt = "[역할] 너는 ~을 잘하는 도우미야.\n[맥락] 지금 상황·데이터는 ~야.\n[작업] ~를 만들어 줘.\n[제약] 조건: index.html 파일 하나 / 한국어 / 외부 라이브러리 없이 …\n[출력] 완성된 전체 코드를 한 번에 줘."
    L2 = page(2, "바이브 코딩", [
        "프롬프트 기본 포맷으로 AI에게 하트 투표 앱을 주문합니다.",
        "AI가 준 코드로 내 앱(<code>index.html</code>)을 바꿔 다시 배포합니다.",
        "메뉴 그림을 더해 한 번 더 배포합니다.",
    ], [
        ("바이브 코딩", f'''
<p><b>바이브 코딩</b>은 사람이 말로 시키고 AI가 코드를 작성하는 방식입니다. 사람은 결과를 확인하고 다시 주문합니다.</p>
{table(["①", "②", "③"], [["주문하기", "결과 확인하기", "고쳐서 다시 주문하기"]])}'''),
        ("프롬프트 기본 포맷", f'''
{code("프롬프트 포맷", E(fmt))}
<p>순서와 이름표를 꼭 지킬 필요는 없습니다. <b>무엇을 만드는지(맥락)</b>와 <b>지켜야 할 조건(제약)</b>을 빠짐없이 적으면 됩니다.</p>'''),
        ("① 하트 투표 앱 주문하기", f'''
<div class="menu-today"><div class="when" id="menuWhen">오늘 메뉴를 불러오는 중입니다.</div><div class="menu-grid" id="menuGrid"></div></div>
<p>수업에서 사용하는 AI에 새 대화를 열고 붙여 넣습니다. 메뉴는 오늘 메뉴로 자동으로 채워져 있습니다.</p>
<div class="codewrap prompt"><span class="label">① 프롬프트</span><button type="button" class="copy-btn">복사</button><pre id="prompt1"></pre></div>
{sample("② AI가 준 코드 (예시)", '<div class="codewrap code"><span class="label">index.html</span><button type="button" class="copy-btn">복사</button><pre id="code1"></pre></div>')}
{note("AI 답과 똑같지 않아도 됩니다. <code>```html</code>과 <code>```</code> 줄, 설명 글은 붙여 넣지 않습니다.")}
<p><b>바꾸는 파일은 <code>index.html</code> 하나뿐입니다.</b> AI가 <code>style.css</code>, <code>script.js</code> 같은 파일을 따로 주면 “index.html 하나에 모두 넣어서 다시 줘”라고 합니다.</p>'''),
        ("② 내 앱 바꾸기", f'''
{ol("1차시에 만든 <code>lunch-app</code> 저장소에서 <code>index.html</code>을 열고 연필 모양 버튼(<b>Edit this file</b>)을 누릅니다.", "내용을 모두 지우고 AI가 준 코드를 붙여 넣습니다.", "<b>Commit changes...</b>를 누르고, 확인 창에서 <b>Commit changes</b>를 한 번 더 누릅니다.", "1~2분 뒤 내 앱 주소(<code>…github.io/lunch-app/</code>)를 새로고침합니다.")}
{ok("같은 주소에서 오늘 메뉴와 하트 버튼이 보이고, 버튼을 누르면 하트 수가 올라갑니다.")}
{note("화면이 비어 있거나 버튼이 움직이지 않으면 앱 화면에서 <b>F12</b>(크롬북은 <b>Ctrl+Shift+J</b>)를 눌러 <b>Console</b>의 빨간 오류 문구를 복사해 같은 AI 대화에 붙여 넣고 고쳐 달라고 합니다.")}'''),
        ("③ 메뉴 그림 더하기", f'''
<div class="codewrap prompt"><span class="label">③ 개선 프롬프트</span><button type="button" class="copy-btn">복사</button><pre id="prompt2"></pre></div>
{sample("② AI가 준 코드 (예시)", '<div class="codewrap code"><span class="label">index.html</span><button type="button" class="copy-btn">복사</button><pre id="code2"></pre></div>')}
{ol("같은 방법으로 <code>index.html</code>을 바꿔 커밋합니다.", "1~2분 뒤 새로고침합니다.")}
{ok("메뉴 이름 옆에 그림이 보입니다.")}'''),
    ], [
        "프롬프트에 맥락과 제약을 넣어 주문했다.",
        "AI가 준 코드로 내 앱을 바꿔 배포했다.",
        "메뉴 그림을 더해 다시 배포했다.",
    ], scripts=['https://greatsong.github.io/screens/meal-dishes.js?v=20261201d', 'https://greatsong.github.io/screens/meal-icons.js?v=20261201d', 'assets/lesson02.js'])

    # ---------------- 3차시 · API (ds-danggok 5차시 순서) ----------------
    url_parts = (
        "https://open.neis.go.kr/hub/mealServiceDietInfo   ← 어디에: 요청 주소" + NL +
        "?Type=json                                        ← 응답 형식 (빠지면 XML로 온다)" + NL +
        "&ATPT_OFCDC_SC_CODE=B10                           ← 교육청: 서울" + NL +
        "&SD_SCHUL_CODE=7010073                            ← 학교: 당곡고" + NL +
        "&MMEAL_SC_CODE=2                                  ← 식사: 중식" + NL +
        "&MLSV_YMD=20261201                                ← 날짜: 하이픈 없는 여덟 자리")
    response = (
        "{" + NL +
        "  \"mealServiceDietInfo\": [" + NL +
        "    { \"head\": [ { \"list_total_count\": 1 } ] }," + NL +
        "    { \"row\": [" + NL +
        "        {" + NL +
        "          \"SCHUL_NM\": \"당곡고등학교\"," + NL +
        "          \"MLSV_YMD\": \"20261201\"," + NL +
        "          \"DDISH_NM\": \"친환경칼슘기장밥 <br/>아욱된장국 (5.6)<br/>부추무침 (5.6.13)<br/>제육볶음 (5.6.10.13)<br/>…\"," + NL +
        "          \"CAL_INFO\": \"752.8 Kcal\"" + NL +
        "        }" + NL +
        "    ] }" + NL +
        "  ]" + NL +
        "}")
    doc = (
        "──── 아래는 나이스 교육정보 개방 포털 문서에서 복사한 부분 ────" + NL +
        "[급식식단정보] 요청 주소: https://open.neis.go.kr/hub/mealServiceDietInfo" + NL +
        "요청변수: Type=json · ATPT_OFCDC_SC_CODE=B10(서울시교육청) · SD_SCHUL_CODE=7010073(당곡고등학교) ·" + NL +
        "  MMEAL_SC_CODE=2(중식) · MLSV_YMD(하루) 또는 MLSV_FROM_YMD, MLSV_TO_YMD(기간), 날짜는 하이픈 없는 여덟 자리" + NL +
        "응답 구조: mealServiceDietInfo의 두 번째 상자 안 row 목록에 날짜별로" + NL +
        "  MLSV_YMD(급식일) · DDISH_NM(메뉴 전체 - <br/>로 구분되고, 메뉴 뒤 괄호 숫자는 알레르기 번호) · CAL_INFO(칼로리)" + NL +
        "  ※ 조회 데이터가 없으면 mealServiceDietInfo가 없고 RESULT의 CODE가 INFO-200이다." + NL +
        "  ※ 인증키가 없으면 한 번에 5건(5일치)까지만 온다.")
    p_date = ("우리 학교 급식을 보여 주는 웹 페이지를 만들어 줘. GitHub Pages에 올릴 거야." + NL + ONEFILE + NL + FETCH + NL +
        "아래에 나이스 문서에서 복사한 내용을 붙였어. 인증키 없이 사용해." + NL +
        "- 날짜를 달력(input type=date)에서 고르면 당곡고등학교의 그날 중식 메뉴를 카드로 보여 줘." + NL +
        "- 날짜의 기본값은 한국 시간 기준 오늘로 해 줘(어느 기기에서 열어도 한국 날짜가 되게)." + NL +
        "- 메뉴 뒤 괄호 속 알레르기 번호는 떼고, 칼로리도 함께 보여 줘." + NL +
        "- 급식이 없는 날은 오류 대신 안내 문구를 보여 줘." + NL +
        "- 한국어 라벨, 초보자용 한국어 주석. index.html 전체 코드를 한 번에 줘." + NL + NL + doc)
    p_often = ("좋아! 이번에는 index.html을 ‘최근 4주 동안 자주 나온 메뉴’ 화면으로 바꿔 줘." + NL +
        "- 인증키 없이는 한 번에 5건까지만 오니까 MLSV_FROM_YMD, MLSV_TO_YMD로 7일씩 나누어 4번 받아 줘." + NL +
        "- 같은 날 같은 메뉴는 하루로 세고, 가장 자주 나온 메뉴 TOP 10을 가로 막대그래프로 보여 줘. 그래프 라이브러리 없이 CSS 막대로 그려 줘." + NL +
        "- 급식이 있었던 날 수를 큰 숫자 카드로 보여 줘." + NL +
        "- 메뉴를 하나 고르면 4주 중 며칠 나왔는지 보여 줘." + NL +
        "- 지금처럼 index.html 파일 하나로, 전체 코드를 한 번에 줘.")
    L3 = page(3, "API", [
        "나이스 급식 API의 요청 주소를 읽고 브라우저로 열어 봅니다.",
        "내 앱에서 급식 데이터를 불러와 오늘 메뉴를 꺼냅니다.",
        "날짜별 급식 화면과 자주 나온 메뉴 화면을 만들어 배포합니다.",
    ], [
        ("API란 무엇일까", f'''
<p><b>API</b>는 정해진 주소로 요청하면 정해진 형식(JSON)으로 데이터를 돌려주는 창구입니다.</p>
{table(["용어", "뜻"], [["요청 주소", "데이터를 요청할 인터넷 주소"], ["요청변수", "주소에 붙여 보내는 조건"], ["응답(JSON)", "돌려받는 데이터"]])}
{note("나이스 급식 API는 인증키 없이도 한 번에 5건까지 답합니다. 오늘은 키 없이 진행합니다.")}'''),
        ("요청 주소 읽기", f'''
{code("요청 주소의 구성", E(url_parts))}
<p>주소 한 줄이 곧 요청입니다. 날짜 값만 바꾸면 그날 급식이 옵니다.</p>'''),
        ("브라우저로 응답 열기", f'''
<p><a id="neisLink" href="#" target="_blank" rel="noopener">오늘 당곡고 중식 응답 열기 ↗</a>를 눌러 아래와 비교합니다.</p>
{code("응답 (일부)", E(response))}
<p>그날 메뉴 전체가 <code>DDISH_NM</code> 한 칸에 <code>&lt;br/&gt;</code>로 이어져 옵니다. 메뉴 뒤 괄호 속 숫자는 알레르기 번호입니다.</p>
{ok("내 화면의 응답에서 <code>DDISH_NM</code>을 찾았습니다.")}
{note("급식이 없는 날에는 메뉴 대신 INFO-200이 나옵니다. 주소 끝의 날짜를 20261201로 바꿔 엽니다.")}'''),
        ("앱에서 원본 보기", f'''
<p>내 앱의 <code>index.html</code>을 아래 코드로 통째로 바꿉니다. 브라우저 주소창에 넣었던 요청을 이번에는 자바스크립트의 <code>fetch</code>가 보냅니다.</p>
{code("index.html", code_of("examples/lesson03/step1_raw.html"))}
{ok("앱 화면에 상태코드 200과 펼쳐지는 JSON이 보입니다.")}'''),
        ("오늘 메뉴 꺼내기", f'''
<p><code>DDISH_NM</code>을 <code>&lt;br/&gt;</code>로 나누어 메뉴 목록을 만들고, 2차시의 하트 버튼에 연결합니다. 아래 코드로 <code>index.html</code>을 통째로 바꿉니다.</p>
{code("index.html", code_of("examples/lesson03/step2_menu.html"))}
{ok("코드에 메뉴 이름을 적지 않았는데도 오늘 메뉴와 하트 버튼이 보입니다.")}'''),
        ("날짜를 골라 보기", f'''
<p>이번에는 문서를 붙여 AI에게 주문합니다.</p>
{prompt("① 프롬프트", p_date)}
{sample("② AI가 준 코드 (예시)", code("index.html", code_of("examples/lesson03/step3_date.html")))}
{ok("날짜를 바꾸면 그날 메뉴가 카드로 나오고, 주말을 고르면 안내 문구가 나옵니다.")}'''),
        ("자주 나온 메뉴", f'''
{prompt("③ 개선 프롬프트", p_often)}
{sample("② AI가 준 코드 (예시)", code("index.html", code_of("examples/lesson03/step4_often.html")))}
{ok("최근 4주 동안 자주 나온 메뉴 TOP 10 막대그래프가 보입니다.")}'''),
    ], [
        "요청 주소를 브라우저로 열어 DDISH_NM을 찾았다.",
        "내 앱에서 급식 JSON을 불러왔다.",
        "날짜별 급식 화면을 배포했다.",
        "자주 나온 메뉴 화면을 배포했다.",
    ], scripts=[], inline='''(function () {
  var d = new Date(Date.now() + 9 * 3600000);
  var k = d.getUTCFullYear() + String(d.getUTCMonth() + 1).padStart(2, '0') + String(d.getUTCDate()).padStart(2, '0');
  document.getElementById('neisLink').href = 'https://open.neis.go.kr/hub/mealServiceDietInfo?Type=json&ATPT_OFCDC_SC_CODE=B10&SD_SCHUL_CODE=7010073&MMEAL_SC_CODE=2&MLSV_YMD=' + k;
})();''')

    # ---------------- 4차시 · 구글 시트 ----------------
    sheet_prompt = ("아래에 붙인 index.html의 하트 버튼을 고쳐서, 하트가 구글 시트에 저장되게 해 줘. 조건:" + NL + ONEFILE + NL + FETCH + NL +
        "- 시트에 연결된 웹 앱 주소는 <script> 맨 위의 const SHEET_URL = \"…/exec\"; 한 줄에 적어 둘게. 그 줄은 그대로 둬." + NL +
        "- 저장: SHEET_URL에 date(여덟 자리 날짜), menu 두 값을 파라미터로 붙여 GET 요청을 보내면 {\"ok\": true}가 와." + NL +
        "  한글이 깨지지 않게 주소에 직접 이어 붙이지 말고 URLSearchParams로 붙여 줘." + NL +
        "- 읽기: SHEET_URL에 date만 붙여 GET 요청을 보내면 {\"ok\": true, \"counts\": {\"메뉴\": 하트 수}}가 와." + NL +
        "- 버튼에는 시트에 저장된 하트 수를 보여 주고, 누르면 저장한 뒤 화면을 새로 그려 줘." + NL +
        "- 오늘 메뉴는 지금 코드처럼 나이스 API로 불러와. 날짜는 한국 시간 기준." + NL +
        "- 한국어 라벨, 초보자용 한국어 주석. index.html 전체 코드를 한 번에 줘.")
    check_table = table(["새 탭에서 열 주소", "결과"], [["<code>웹앱URL?date=20261201&amp;menu=시험</code>", '<code>{"ok":true}</code>가 보이고 시트에 한 줄이 생깁니다.'], ["<code>웹앱URL?date=20261201</code>", '<code>{"ok":true,"counts":{"시험":1}}</code>가 보입니다.']])
    name_table = table(["시트에 저장해도 되는 것", "저장하지 않는 것"], [["날짜, 메뉴, 하트 수, 참가 코드", "이름, 학번, 전화번호, 비밀번호, 인증키"]])
    L4 = page(4, "구글 시트", [
        "구글 시트와 Apps Script로 하트를 저장할 웹 앱을 만듭니다.",
        "웹 앱 주소를 <code>index.html</code>의 <code>&lt;script&gt;</code> 맨 위에 적습니다.",
        "하트가 시트에 저장되는 앱으로 바꿔 배포합니다.",
    ], [
        ("왜 저장이 필요할까", f'''
<p>2·3차시에 만든 하트 버튼의 하트는 브라우저 탭 안의 변수(<code>hearts</code>)에만 있습니다. 새로고침하면 사라지고, 다른 사람의 화면에는 보이지 않습니다. 앱 바깥의 저장소가 필요합니다.</p>
<p class="mini-note">학교 구글 계정으로 진행합니다. 배포할 때 <b>모든 사용자</b>가 보이지 않으면 개인 @gmail.com 계정으로 다시 만듭니다.</p>'''),
        ("시트와 웹 앱 만들기", f'''
{ol('주소창에 <a href="https://sheets.new" target="_blank" rel="noopener">sheets.new</a>를 입력해 새 시트를 만들고, A1에 <b>시각</b>, B1에 <b>날짜</b>, C1에 <b>메뉴</b>를 적습니다.',
    "메뉴 <b>확장 프로그램 → Apps Script</b>를 누릅니다.",
    "이미 적힌 <code>function myFunction()</code>을 모두 지우고 아래 코드를 붙여 넣은 뒤 저장(💾)합니다. 실행(▶)은 누르지 않습니다.")}
{code("Code.gs", code_of("examples/sheet/Code_v1.gs"))}
{ol("오른쪽 위 <b>배포 → 새 배포</b> → 유형 선택 옆 톱니바퀴(⚙) → <b>웹 앱</b>을 고릅니다.",
    "<b>실행</b>은 <b>나</b>, <b>액세스 권한</b>은 <b>모든 사용자</b>로 고르고 <b>배포</b>를 누릅니다.",
    "<b>액세스 승인</b> → 계정 선택 → <b>고급</b> → <b>(안전하지 않음)으로 이동</b> → <b>허용</b>을 누릅니다. 내가 만든 스크립트라서 나오는 경고입니다.",
    "마지막에 나오는 <b>웹 앱 URL</b>(<code>/exec</code>로 끝나는 주소)을 복사합니다. 배포 ID가 아니라 URL입니다.")}'''),
        ("중간 점검", f'''
<p>앱을 고치기 전에 웹 앱부터 시험합니다.</p>
{check_table}
{ok("두 주소가 모두 위처럼 나오면 구글 쪽은 완성입니다. 시험으로 넣은 2행은 행 번호를 오른쪽 클릭해 <b>행 삭제</b>로 지웁니다.")}
<div class="callout warn"><div class="h">🧯 로그인 화면이 나오거나 앱에서 “Failed to fetch” · “Unexpected token” 오류가 나면</div><p>액세스 권한이 <b>모든 사용자</b>인지, 주소가 <code>/exec</code>까지 모두 복사되었는지 확인합니다. 권한은 <b>배포 → 배포 관리 → 편집(연필)</b>에서 바꾸고, 버전을 <b>새 버전</b>으로 골라 다시 배포합니다. 새 배포를 만들면 주소가 바뀝니다.</p></div>'''),
        ("코드에 웹 앱 주소 넣기", f'''
<p>복사한 웹 앱 URL은 <code>index.html</code>의 <code>&lt;script&gt;</code> 맨 위에 한 줄로 적습니다. AI에게 주문할 때도 이 한 줄을 그대로 두라고 합니다.</p>
{code("index.html의 &lt;script&gt; 맨 위", 'const SHEET_URL = "https://script.google.com/macros/s/…/exec";')}
<p>내 앱 저장소는 공개(Public)라서 <b>이 주소는 누구나 볼 수 있습니다.</b> 그래서 시트에는 아래 왼쪽만 저장합니다. Apps Script도 여덟 자리 날짜와 짧은 메뉴 이름만 받게 되어 있습니다.</p>
{name_table}
{note("따옴표 안에는 내가 복사한 <code>/exec</code> 주소 전체를 붙여 넣습니다. 앞뒤에 빈칸이 들어가지 않게 합니다.")}'''),
        ("AI에게 저장하는 앱 주문하기", f'''
<p>아래 프롬프트를 복사하고, 그 밑에 3차시 ‘오늘 메뉴 꺼내기’의 <code>index.html</code> 코드를 붙여 함께 보냅니다.</p>
{prompt("① 프롬프트", sheet_prompt)}
{prompt("③ 개선 프롬프트", "좋아! 이어서 고쳐 줘." + NL + "- 하트 버튼 아래에 오늘의 하트 순위를 가로 막대그래프로 보여 줘." + NL + "- 하트가 하나도 없으면 그래프 대신 안내 문구를 보여 줘." + NL + "- 지금처럼 index.html 파일 하나로, 전체 코드를 한 번에 줘.")}
{sample("② AI가 준 코드 (③까지 반영한 예시)", code("index.html", code_of("examples/lesson04/index.html")))}
{ok("하트를 누르면 시트에 한 줄이 생기고, 새로고침하거나 다른 기기에서 열어도 하트 수가 남아 있습니다.")}
{note("하트가 저장되지 않으면 <code>SHEET_URL</code>의 주소가 <code>/exec</code>까지 모두 들어갔는지, 웹 앱의 액세스 권한이 <b>모든 사용자</b>인지 확인합니다.")}'''),
    ], [
        "중간 점검 주소 두 개로 저장과 읽기를 확인했다.",
        "웹 앱 주소를 index.html의 SHEET_URL 줄에 적었다.",
        "하트가 시트에 저장되고 새로고침해도 남는다.",
    ], scripts=[])
    return L2, L3, L4
