# 2~4차시(공통) 페이지 정의. 학생 앱은 index.html 한 파일(HTML·CSS·JS)이다(2026-12-21, 스트림릿 뺌). build_pages.py 가 불러 쓴다. snui 2026 교재(1·3·4일차)의 순서를 따른다.
import textwrap
import sheet_prompts
from guide_parts import CYCLE, flow, mock, notepad, hl, btn, field, step, num, stage, upload_steps, DEPLOY
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# 모든 프롬프트가 함께 쓰는 조건 한 줄. 연결 오류나 두 번 누름 같은 처리는 프롬프트에 적지 않고 callSheet 함수(examples/sheet/callSheet.js)에 넣어 두었다
ONEFILE = "- index.html 파일 하나로, 외부 라이브러리 없이 전체 코드를 한 번에 줘."
AGAIN = "- 이번에도 index.html 전체 코드를 한 번에 줘."
VOTES = "https://script.google.com/macros/s/AKfycbzB-wjnRBZgbcumLMfQlc3-EZVv7LXr-rKBPY5QzJSf63OKr4Xlc0-5SAL2iQnmo8fJuA/exec?api=votes"


def mistakes():
    """배포할 때 많이 틀리는 다섯 가지(4 · 6차시 함께 씀, 2026-12-24 수업에서 연결 실패가 많아 넣음)."""
    rows = [("저장(💾)하지 않고 배포했다", "코드를 붙여 넣고 <b>저장</b>한 다음 배포합니다."),
            ("액세스 권한이 ‘나만’이거나 ‘Google 계정이 있는 모든 사용자’다", "그냥 <b>모든 사용자</b>를 고릅니다. 이름이 비슷하니 끝까지 읽습니다."),
            ("구글 계정을 여러 개 로그인해 두었다", "<b>시크릿 창</b>을 열어 한 계정으로만 로그인하고 만듭니다."),
            ("배포 ID나 시트 주소, <code>/dev</code> 주소를 복사했다", "<b>웹 앱</b> 아래의 URL을 복사합니다. <code>/exec</code>로 끝납니다."),
            ("코드나 권한을 고치고 저장만 했다", "<b>배포 관리 → 편집(연필) → 새 버전 → 배포</b>까지 해야 바뀝니다.")]
    body = "".join(f"<tr><td>{i}. {a}</td><td>{b}</td></tr>" for i, (a, b) in enumerate(rows, 1))
    return ('<div class="callout warn" id="mistakes"><div class="h">⚠️ 많이 틀리는 다섯 가지</div><p>배포하기 전에 한 번, 연결이 안 될 때 한 번 더 봅니다.</p>'
            f'<table class="daymap"><thead><tr><th>이렇게 하면 연결이 안 될 수 있습니다</th><th>이렇게 합니다</th></tr></thead><tbody>{body}</tbody></table></div>')


def checker(need=""):
    return f'''<div class="callout check"><div class="h">🔌 시트 연결 점검</div>
<p><input type="url" id="sheetUrl"{need} placeholder="https://script.google.com/…/exec" aria-label="웹 앱 URL" style="width:100%;box-sizing:border-box;font-size:16px;padding:8px 10px"></p>
<p><button type="button" id="sheetCheck" style="font-size:16px;padding:8px 16px;cursor:pointer">점검하기</button></p></div>
<p id="sheetResult" role="status"></p>
<div id="sheetHelp" class="callout warn" hidden><div class="h">🧯 이 순서대로 다시 배포해 보세요</div>
<ol><li>Apps Script에 교재 코드가 들어 있는지 보고 <b>저장(💾)</b>합니다.</li>
<li><b>배포 → 배포 관리 → 편집(연필)</b>을 누릅니다.</li>
<li>버전은 <b>새 버전</b>, 액세스 권한은 <b>모든 사용자</b>로 바꾸고 <b>배포</b>를 누릅니다.</li>
<li><b>웹 앱 URL</b>을 다시 복사해 점검합니다. 방금 배포했다면 1분쯤 뒤에 한 번 더 점검합니다.</li></ol>
<p>그래도 안 되면 <a data-open target="_blank" rel="noopener">내 웹 앱 주소 ↗</a>를 마우스 오른쪽 버튼으로 눌러 <b>시크릿 창</b>에서 엽니다. 나온 화면을 아래에서 찾습니다.</p>
<table class="daymap"><thead><tr><th>나온 화면</th><th>까닭과 고치는 법</th></tr></thead><tbody>
<tr><td>구글 로그인 화면, 권한이 필요하다는 화면</td><td>액세스 권한이 <b>모든 사용자</b>가 아닙니다. <b>Google 계정이 있는 모든 사용자</b>도 안 됩니다. ‘모든 사용자’가 목록에 없으면 개인 @gmail.com 계정으로 새 시트부터 만듭니다.</td></tr>
<tr><td><code>doGet</code> 함수를 찾을 수 없다는 글</td><td>코드를 저장하기 전에 배포했습니다. 저장하고 <b>새 버전</b>으로 다시 배포합니다.</td></tr>
<tr><td><code>getSheets</code>, <code>null</code>이 들어간 오류</td><td>시트와 이어지지 않은 스크립트입니다. 구글 시트의 <b>확장 프로그램 → Apps Script</b>에서 다시 만듭니다.</td></tr>
<tr><td>파일을 찾을 수 없거나 열 수 없다는 화면</td><td>주소가 잘렸거나 다른 주소입니다. <b>배포 관리</b>에서 웹 앱 URL을 다시 복사합니다. 주소와 권한이 맞는데도 시크릿 창에서만 안 열리면 선생님께 알리고, 개인 @gmail.com 계정으로 새 시트부터 만듭니다.</td></tr>
<tr><td><code>{{"ok":true, …}}</code></td><td>웹 앱은 됩니다. 점검하기를 다시 누릅니다.</td></tr></tbody></table></div>'''


def build(page, ok, note, prompt, code, sample, table, steps, ol, ul, code_of, E, NL):
    # ---------------- 2차시 · 바이브 코딩 ----------------
    fmt = "[역할] 너는 ~을 잘하는 도우미야.\n[맥락] 지금 상황·데이터는 ~야.\n[작업] ~를 만들어 줘.\n[제약] index.html 파일 하나로, 외부 라이브러리 없이 …\n[출력] 완성된 전체 코드를 한 번에 줘."
    change = stage("A", "메모장에서 바꾸고 확인하기",
        step(f'<p>{num(1)}<code>lunch-app</code> 폴더의 <code>index.html</code>에서 마우스 오른쪽 버튼 → <b class="k">연결 프로그램 → 메모장</b>을 누릅니다.</p>'
             f'<p>{num(2)}<b class="k">Ctrl+A</b>로 모두 선택하고, AI가 준 코드를 <b class="k">Ctrl+V</b>로 붙여 넣습니다.</p>'
             f'<p>{num(3)}<b class="k">Ctrl+S</b>로 저장합니다.</p>',
             notepad("&lt;!DOCTYPE html&gt;\n&lt;html lang=\"ko\"&gt;\n… AI가 준 코드 …\n&lt;/html&gt;", n=2)),
        step(f'<p>{num(4)}<code>index.html</code>을 더블 클릭해 엽니다. 이미 열려 있으면 <b class="k">F5</b>로 새로고침합니다.</p>'
             '<p class="mini-note">컴퓨터에 파일이 없으면 메모장을 새로 열어 붙여 넣고, <a href="lesson01.html#local">1차시처럼</a> <code>index.html</code>로 저장합니다.</p>',
             mock("파일 | C:/…/index.html", '<div class="app"><h1>두근두근 급식실</h1><p>오늘의 메뉴에 하트를 눌러 주세요.</p></div><div style="margin-top:8px"><span class="btn">비빔밥 ❤️ 3</span><span class="btn">미역국 ❤️ 1</span></div>', "", reload=4)), opened=True)
    upload = stage("A", "바꾼 파일 올리기", upload_steps(), opened=True)
    L2 = page(2, "바이브 코딩", [
        "프롬프트 기본 포맷으로 AI에게 하트 투표 앱을 주문합니다.",
        "AI가 준 코드로 <code>index.html</code>을 바꾸고 내 컴퓨터에서 확인합니다.",
        "메뉴 그림을 더하고, 마음에 들면 GitHub Pages로 인터넷에 공개합니다.",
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
<p>앞으로 앱은 항상 이 순서로 고칩니다.</p>
{CYCLE}
<div class="guide">{change}</div>
{ok("내 컴퓨터의 브라우저에서 오늘 메뉴와 하트 버튼이 보이고, 버튼을 누르면 하트 수가 올라갑니다.")}
{note("화면이 비어 있거나 버튼이 움직이지 않으면 앱 화면에서 <b>F12</b>(크롬북은 <b>Ctrl+Shift+J</b>)를 눌러 <b>Console</b>의 빨간 오류 문구를 복사해 같은 AI 대화에 붙여 넣고 고쳐 달라고 합니다.")}'''),
        ("③ 메뉴 그림 더하기", f'''
<div class="codewrap prompt"><span class="label">③ 개선 프롬프트</span><button type="button" class="copy-btn">복사</button><pre id="prompt2"></pre></div>
{sample("② AI가 준 코드 (예시)", '<div class="codewrap code"><span class="label">index.html</span><button type="button" class="copy-btn">복사</button><pre id="code2"></pre></div>')}
<p>같은 방법으로 메모장에서 코드를 바꿔 저장하고 새로고침합니다.</p>
{ok("메뉴 이름 옆에 그림이 보입니다.")}'''),
        ("인터넷에 공개하기", f'''
<p>화면이 마음에 들면 공개합니다. 이렇게 인터넷에 공개하는 일을 <b>배포</b>라고 합니다. GitHub에 로그인하고 시작합니다. 아직 가입하지 않았으면 <a href="lesson01.html#account">1차시 5절</a>을 먼저 합니다.</p>
{note("저장소와 앱은 누구나 볼 수 있습니다. 이름, 학번, 비밀번호는 코드에 적지 않습니다.")}
{DEPLOY}
{ok("<code>…github.io/lunch-app/</code> 주소에 메뉴 그림과 하트 버튼이 보입니다. 이 주소를 클래스룸 댓글로 냅니다.")}'''),
    ], [
        "프롬프트에 맥락과 제약을 넣어 주문했다.",
        "AI가 준 코드로 내 앱을 바꾸고 내 컴퓨터에서 확인했다.",
        "메뉴 그림을 더한 앱을 GitHub Pages로 공개했다.",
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
    p_date = ("우리 학교 급식을 보여 주는 웹 페이지를 만들어 줘." + NL +
        "- 날짜를 고르면 그날 점심 메뉴와 칼로리를 보여 줘. 처음에는 오늘(한국 시간) 급식이 보이게 해 줘." + NL +
        "- 메뉴 뒤 알레르기 번호는 떼고, 급식이 없는 날은 안내 문구를 보여 줘." + NL +
        ONEFILE + NL + NL + doc)
    p_often = ("좋아! 이번에는 ‘최근 4주(28일) 동안 자주 나온 메뉴’ 화면으로 바꿔 줘." + NL +
        "- 가장 자주 나온 메뉴 TOP 10을 가로 막대그래프로 보여 줘." + NL +
        "- 급식이 있었던 날이 며칠인지, 고른 메뉴가 며칠 나왔는지도 보여 줘." + NL +
        "- 한 번에 5일치까지만 오니까 1주씩 나누어 받아 줘." + NL + AGAIN)
    L3 = page(3, "API", [
        "나이스 급식 API의 요청 주소를 읽고 브라우저로 열어 봅니다.",
        "내 앱에서 급식 데이터를 불러와 오늘 메뉴를 꺼냅니다.",
        "날짜별 급식 화면과 자주 나온 메뉴 화면을 만들고, 마음에 들면 공개합니다.",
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
<p>메모장에서 <code>index.html</code>을 아래 코드로 통째로 바꿔 저장하고 새로고침합니다(<a href="lesson02.html#s4">바꾸는 방법</a>). 브라우저 주소창에 넣었던 요청을 이번에는 자바스크립트의 <code>fetch</code>가 보냅니다.</p>
{code("index.html", code_of("examples/lesson03/step1_raw.html"))}
{ok("앱 화면에 상태코드 200과 JSON이 보입니다.")}
{note("급식이 없는 날에는 JSON에 INFO-200이 나옵니다. 연결은 잘 된 것이니 다음으로 넘어갑니다.")}'''),
        ("오늘 메뉴 꺼내기", f'''
<p><code>DDISH_NM</code>을 <code>&lt;br/&gt;</code>로 나누어 메뉴 목록을 만들고, 2차시의 하트 버튼에 연결합니다. 오늘 급식이 없으면(주말, 방학) 가장 최근 급식을 찾아 보여 줍니다. 아래 코드로 <code>index.html</code>을 통째로 바꿉니다.</p>
{code("index.html", code_of("examples/lesson03/step2_menu.html"))}
{ok("코드에 메뉴 이름을 적지 않았는데도 급식 메뉴와 하트 버튼이 보입니다.")}'''),
        ("날짜를 골라 보기", f'''
<p>이번에는 문서를 붙여 AI에게 주문합니다.</p>
{prompt("① 프롬프트", p_date)}
{sample("② AI가 준 코드 (예시)", code("index.html", code_of("examples/lesson03/step3_date.html")))}
<p>AI가 준 코드는 메모장을 새로 열어 붙여 넣고, <code>lunch-app</code> 폴더에 <code>date.html</code>로 저장합니다. 더블 클릭해 확인합니다.</p>
{ok("날짜를 바꾸면 그날 메뉴가 카드로 나오고, 주말을 고르면 안내 문구가 나옵니다.")}'''),
        ("자주 나온 메뉴", f'''
{prompt("③ 개선 프롬프트", p_often)}
{sample("② AI가 준 코드 (예시)", code("index.html", code_of("examples/lesson03/step4_often.html")))}
<p>이번에는 <code>often.html</code>로 저장하고 확인합니다. <code>date.html</code>과 <code>often.html</code>은 5차시에 하나로 합칩니다.</p>
{ok("최근 4주 동안 자주 나온 메뉴 TOP 10 막대그래프가 보입니다.")}'''),
        ("GitHub에 올려 공개하기", f'''
<p>마음에 들면 <code>index.html</code>, <code>date.html</code>, <code>often.html</code> 세 파일을 <code>lunch-app</code> 저장소에 함께 끌어 올립니다. 2차시에 켠 Pages는 그대로라서 파일만 올리면 됩니다.</p>
<div class="guide" id="upload">{upload}</div>
{ok("<code>…github.io/lunch-app/date.html</code>과 <code>…/often.html</code>이 열립니다.")}'''),
    ], [
        "요청 주소를 브라우저로 열어 DDISH_NM을 찾았다.",
        "내 앱에서 급식 JSON을 불러왔다.",
        "날짜별 급식과 자주 나온 메뉴 화면을 내 컴퓨터에서 확인했다.",
        "세 파일을 GitHub에 올려 공개했다.",
    ], scripts=[], inline='''(function () {
  var d = new Date(Date.now() + 9 * 3600000);
  var k = d.getUTCFullYear() + String(d.getUTCMonth() + 1).padStart(2, '0') + String(d.getUTCDate()).padStart(2, '0');
  document.getElementById('neisLink').href = 'https://open.neis.go.kr/hub/mealServiceDietInfo?Type=json&ATPT_OFCDC_SC_CODE=B10&SD_SCHUL_CODE=7010073&MMEAL_SC_CODE=2&MLSV_YMD=' + k;
})();''')

    # ---------------- 4차시 · 구글 시트 ----------------
    # 배포 화면 그림. 연결이 안 되는 학생이 많아 순서와 고를 값을 그림으로 보여 준다(2026-12-24)
    deploy = stage("A", "저장한 다음 배포하기",
        step(f'<p>{num(1)}코드를 붙여 넣은 뒤 <b class="k">저장(💾)</b>을 누릅니다. 저장하지 않고 배포하면 옛 코드가 배포됩니다.</p>'
             f'<p>{num(2)}오른쪽 위 <b class="k">배포 → 새 배포</b>를 누릅니다.</p>',
             mock("script.google.com", '<div class="row">' + btn("💾", "", 1) + '<span class="muted">▶ 실행</span><span style="margin-left:auto">' + btn("배포 ▾", "blue", 2) + '</span></div><div class="editor" style="margin-top:14px">// 두근두근 급식실 · 투표 저장소\nfunction doGet(e) {{\n  …</div>'.replace("{{", "{"))),
        step(f'<p>{num(3)}유형 선택 옆 <b class="k">톱니바퀴(⚙) → 웹 앱</b>을 고릅니다.</p>'
             f'<p>{num(4)}<b class="k">다음 사용자 인증 정보로 실행</b>은 <b>나</b>로 둡니다.</p>'
             f'<p>{num(5)}<b class="k">액세스 권한이 있는 사용자</b>를 <b>모든 사용자</b>로 바꿉니다. 처음에는 ‘나만’으로 되어 있습니다. <b>Google 계정이 있는 모든 사용자</b>는 안 됩니다.</p>'
             f'<p>{num(6)}<b class="k">배포</b>를 누릅니다.</p>',
             mock("새 배포", '<div class="row"><b>유형 선택</b>' + btn("⚙", "", 3) + '<span class="tag">웹 앱</span></div>' + field("다음 사용자 인증 정보로 실행", "나 ▾", 4) + field("액세스 권한이 있는 사용자", "모든 사용자 ▾", 5) + '<div style="text-align:right">' + btn("배포", "blue", 6) + '</div>')),
        step(f'<p>{num(7)}<b class="k">액세스 승인</b> → 내 계정을 고릅니다.</p>'
             f'<p>{num(8)}<b class="k">고급 → (안전하지 않음)으로 이동 → 허용</b>을 누릅니다. 내가 만든 스크립트라서 나오는 경고입니다.</p>'
             f'<p>{num(9)}마지막 창에서 <b class="k">웹 앱</b> 아래의 <b class="k">URL</b>을 복사합니다. 그 위의 배포 ID가 아닙니다.</p>',
             mock("새 배포", '<p class="muted">배포 ID</p><div class="box">AKfycb…</div><p style="margin-top:14px"><b>웹 앱</b></p><p class="muted">URL</p>' + hl(9, '<div class="box">https://script.google.com/…/exec</div>', True))),
        opened=True, id="deploy")
    test_table = table(["해 볼 것", "나와야 하는 것"], [
        ["날짜와 메뉴를 넣고 <b>저장하기</b>", '<code>{"ok": true}</code>가 보이고 구글 시트에 한 줄이 생깁니다.'],
        ["<b>읽어 오기</b>", "방금 저장한 메뉴와 하트 수가 보입니다."],
        ["<b>저장하기</b>를 한 번 더 누르고 <b>읽어 오기</b>", "그 메뉴의 숫자가 1 늘어납니다."],
        ["날짜 칸을 비우고 <b>저장하기</b>", "빨간 글씨로 까닭이 나오고, 시트에는 줄이 생기지 않습니다."]])
    word_table = table(["코드에서 찾아볼 것", "하는 일"], [
        ["<code>SHEET_URL</code>", "내 시트의 웹 앱 주소"],
        ["<code>callSheet({ date: …, menu: … })</code>", "하트를 누를 때 시트에 한 줄을 저장합니다."],
        ["<code>callSheet({ date: … })</code>", "앱을 열 때 하트 수를 읽어 옵니다."]])
    name_table = table(["시트에 저장해도 되는 것", "저장하지 않는 것"], [["날짜, 메뉴, 하트 수, 참가 코드", "이름, 학번, 전화번호, 비밀번호, 인증키"]])
    L4 = page(4, "구글 시트", [
        "구글 시트와 Apps Script로 하트를 저장할 웹 앱을 만듭니다.",
        "시트와 주고받는 <code>callSheet</code> 함수를 만들어 시험합니다.",
        "시험한 함수를 내 앱에 연결하고, 새로고침 버튼을 더합니다.",
    ], [
        ("왜 저장이 필요할까", f'''
<p>2·3차시에 만든 하트 버튼의 하트는 브라우저 탭 안의 변수(<code>hearts</code>)에만 있습니다. 새로고침하면 사라지고, 다른 사람의 화면에는 보이지 않습니다. 앱 바깥의 저장소가 필요합니다.</p>
{flow(("📱", "내 앱", "<code>callSheet</code> 함수가 웹 앱 주소를 부릅니다"), ("→", "저장 · 읽기"), ("📮", "웹 앱", "<code>Code.gs</code>가 부탁을 받아 처리합니다"), ("→", "한 줄 쓰기 · 세기"), ("📊", "구글 시트", "하트가 한 줄씩 쌓입니다", "go"))}
<p>오른쪽부터 만듭니다. <b>시트와 웹 앱 → callSheet 함수 → 내 앱</b> 순서이고, 하나가 되는지 확인한 다음에 다음 것을 만듭니다.</p>
<p class="mini-note">학교 구글 계정으로 진행합니다. 배포할 때 <b>모든 사용자</b>가 보이지 않으면 개인 @gmail.com 계정으로 다시 만듭니다.</p>'''),
        ("시트와 웹 앱 만들기", f'''
{ol('주소창에 <a href="https://sheets.new" target="_blank" rel="noopener">sheets.new</a>를 입력해 새 시트를 만들고, A1에 <b>시각</b>, B1에 <b>날짜</b>, C1에 <b>메뉴</b>를 적습니다.',
    "메뉴 <b>확장 프로그램 → Apps Script</b>를 누릅니다.",
    "이미 적힌 <code>function myFunction()</code>을 모두 지우고 아래 코드를 붙여 넣은 뒤 저장(💾)합니다. 실행(▶)은 누르지 않습니다.")}
{code("Code.gs", code_of("examples/sheet/Code_v1.gs"))}
<p>이 코드는 두 가지 일을 합니다. <b>날짜와 메뉴</b>가 함께 오면 시트에 한 줄을 저장하고, <b>날짜만</b> 오면 그날의 하트 수를 세어 돌려줍니다.</p>
{mistakes()}
<div class="guide">{deploy}</div>
{ok("<code>https://script.google.com/</code>으로 시작해 <code>/exec</code>로 끝나는 주소를 복사했습니다.")}'''),
        ("웹 앱 주소로 저장하고 읽어 보기", f'''
<p>앱을 만들기 전에 웹 앱부터 시험합니다. 복사한 <b>웹 앱 URL</b>을 붙여 넣고 <b>점검하기</b>를 누릅니다.</p>
{checker()}
{ok("‘시트와 연결됐습니다’가 나오고, 시트에 <b>연결시험</b> 한 줄이 생겼습니다. 이 줄은 지워도 되고 그대로 두어도 됩니다.")}
<div id="sheetTry" hidden>
<p>이제 주소를 직접 열어 봅니다. 주소 뒤에 무엇을 붙이느냐에 따라 웹 앱이 하는 일이 달라집니다.</p>
{table(["눌러서 열기", "주소 뒤에 붙은 것", "웹 앱의 답"], [
    ['<a data-try="?date=20261224&amp;menu=비빔밥" target="_blank" rel="noopener">저장하기 ↗</a>', "<code>?date=20261224&amp;menu=비빔밥</code>", '<code>{"ok":true}</code>, 시트에 한 줄이 생깁니다.'],
    ['<a data-try="?date=20261224" target="_blank" rel="noopener">읽어 오기 ↗</a>', "<code>?date=20261224</code>", '<code>{"ok":true,"counts":{"비빔밥":1}}</code>']])}
{ok("저장하기를 한 번 더 열고 읽어 오기를 새로고침하면 숫자가 1 늘어납니다.")}
{note("구글 계정을 여러 개 로그인해 두면 권한이 맞아도 ‘파일을 열 수 없음’이 나올 수 있습니다. 점검하기가 됐다면 그대로 다음으로 가도 됩니다.")}
</div>'''),
        ("시트와 주고받는 함수 만들기", f'''
<p>방금은 주소를 손으로 열었습니다. 앱에서는 <b>함수</b>가 대신 엽니다. 이 함수의 이름을 <code>callSheet</code>로 정하고, 내 앱에 넣기 전에 따로 만들어 시험합니다.</p>
<p>새 대화를 열고 아래 프롬프트를 보냅니다. 점검하기에 성공했다면 내 웹 앱 주소가 이미 들어 있습니다.</p>
{prompt("① 함수 만들기 프롬프트", sheet_prompts.CALL)}
<p>AI가 준 코드는 메모장을 새로 열어 붙여 넣고, <code>lunch-app</code> 폴더에 <code>sheet.html</code>로 저장합니다. 더블 클릭해 열고 차례로 시험합니다.</p>
{test_table}
{sample("AI가 준 코드 (예시)", code("sheet.html", code_of("examples/lesson04/sheet.html")))}
{ok("네 가지가 모두 되면 함수가 완성된 것입니다. 안 되는 것이 있으면 무엇을 눌렀고 무엇이 나왔는지 같은 대화에 적어 고친 뒤 다음으로 갑니다.")}
{note("코드에 <code>내_웹앱_ID</code>가 그대로 보이면 위에서 점검하기를 먼저 하고 프롬프트를 다시 복사합니다. 페이지를 새로 열었을 때도 다시 점검합니다.")}'''),
        ("시험한 함수를 내 앱에 연결하기", f'''
<p><b>같은 대화에 이어서</b> 보냅니다. 3차시 ‘오늘 메뉴 꺼내기’ 코드가 들어 있습니다.</p>
{prompt("② 앱에 연결하기 프롬프트", sheet_prompts.APP)}
<p>AI가 준 코드로 <code>index.html</code>을 메모장에서 바꿔 저장하고(<a href="lesson02.html#s4">바꾸는 방법</a>), 새로고침해 하트를 눌러 봅니다. 내 컴퓨터에서 눌러도 시트에 저장됩니다.</p>
{ok("하트를 누르면 시트에 한 줄이 생기고, 브라우저를 새로고침해도 하트 수가 남아 있습니다.")}
<p>메모장에서 <b>Ctrl+F</b>로 아래 낱말을 찾아봅니다. 하트 버튼과 시트가 어디에서 이어지는지 보입니다.</p>
{word_table}
<p>구글 시트는 한 번 저장하거나 읽는 데 <b>2초쯤</b> 걸립니다. 그래서 숫자를 먼저 올려 보여 주고, 저장하는 동안 버튼을 잠급니다.</p>
{note("대화 창을 닫았다면 새 대화에 ② 프롬프트를 붙이고, 그 밑에 <code>sheet.html</code>의 코드를 붙여 함께 보냅니다.")}
<p>내 앱 저장소는 공개(Public)라서 <b>SHEET_URL은 누구나 볼 수 있습니다.</b> 그래서 시트에는 아래 왼쪽만 저장합니다.</p>
{name_table}'''),
        ("새로고침 버튼 더하기", f'''
<p>친구가 하트를 눌러도 이미 열어 둔 내 화면의 숫자는 그대로입니다. 앱은 <b>시트를 읽을 때만</b> 새 숫자를 알 수 있습니다. 시트를 다시 읽는 버튼을 붙입니다.</p>
{prompt("③ 새로고침 프롬프트", sheet_prompts.REFRESH)}
<p>코드를 바꿔 저장하고 앱을 다시 연 다음, 친구가 누른 것처럼 시험합니다.</p>
{ol("구글 시트에서 방금 생긴 줄 하나를 복사해 바로 아래 빈 줄에 붙여 넣습니다.", "앱 화면의 하트 수가 그대로인지 봅니다.", "앱의 <b>새로고침</b> 버튼을 누릅니다.")}
{ok("그 메뉴의 하트 수가 1 늘어납니다.")}
<p>시간이 남으면 하나 더 주문합니다.</p>
{prompt("④ 하트 순위 프롬프트", sheet_prompts.RANK)}
{sample("AI가 준 코드 (④까지 반영한 예시)", code("index.html", code_of("examples/lesson04/index.html")))}'''),
        ("GitHub에 올려 공개하기", f'''
<p>잘 되면 <code>index.html</code>을 <code>lunch-app</code> 저장소에 올립니다(<a href="lesson03.html#upload">올리는 방법</a>). <code>sheet.html</code>은 시험용이라 올리지 않습니다.</p>
{ok("휴대폰으로 내 앱 주소를 열어 하트를 누르고, 컴퓨터에서 새로고침 버튼을 누르면 같은 하트 수가 보입니다.")}'''),
    ], [
        "웹 앱 주소로 시트에 저장하고 읽어 보았다.",
        "sheet.html에서 callSheet 함수의 저장과 읽기를 시험했다.",
        "하트가 시트에 저장되고 브라우저를 새로고침해도 남는다.",
        "새로고침 버튼을 누르면 시트의 하트 수를 다시 읽는다.",
        "GitHub에 올린 앱에서도 하트 수가 보인다.",
    ], scripts=["assets/sheetcheck.js"])
    return L2, L3, L4
