"""2~8차시 학생용 페이지를 만든다. 기준 코드는 examples/ 의 실행 확인한 index.html(HTML·CSS·JS 한 파일)을 그대로 넣는다.
교재에는 따라 할 절차와 완료 기준만 둔다(판단·성찰 질문은 교사가 말로 한다).
사용: python3 tools/build_pages.py   (dglunch 폴더에서)"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import core_pages  # noqa: E402
from guide_parts import CYCLE  # noqa: E402

NL = chr(10)
E = lambda s: html.escape(s, quote=False)
code_of = lambda p: E((ROOT / p).read_text(encoding="utf-8").rstrip())

TITLES = {
    1: "이 데이터가 있다면 우리가 어떤 문제를 해결할 수 있을까?",
    2: "바이브 코딩으로 하트 투표 앱 만들기",
    3: "API로 우리 학교 급식 불러오기",
    4: "구글 시트에 하트 저장하기",
    5: "한 파일 두 화면과 프로젝트 시작",
    6: "팀 앱 만들기",
    7: "다른 모둠과 앱 시험하고 고치기",
    8: "팀 앱 시연과 제출",
}
SPLIT = {2: ("바이브 코딩으로", "하트 투표 앱 만들기"),
         3: ("API로", "우리 학교 급식 불러오기"),
         4: ("구글 시트에", "하트 저장하기"),
         5: ("한 파일 두 화면과", "프로젝트 시작"),
         6: ("팀 앱", "만들기"),
         7: ("다른 모둠과 앱", "시험하고 고치기"),
         8: ("팀 앱", "시연과 제출")}


def polite(t):
    """체크 문장의 해라체(~했다, ~된다)를 합쇼체(~했습니다, ~됩니다)로 바꾼다."""
    if not t.endswith("다."):
        return t
    stem, last = t[:-2], t[-3]
    code = ord(last) - 0xAC00
    if t.endswith("는다."):     # 남는다 → 남습니다
        return t[:-3] + "습니다."
    if 0 <= code < 11172:
        jong = code % 28
        if jong == 20:          # ㅆ: 했다 → 했습니다
            return stem + "습니다."
        if jong == 4:           # ㄴ: 된다 → 됩니다
            base = chr(ord(last) - 4 + 17)
            return t[:-3] + base + "니다."
        if last == "는":        # 남는다 → 남습니다
            return t[:-3] + "습니다."
    if stem.endswith("있"):
        return stem + "습니다."
    return stem + "습니다."


def ok(t): return f'<p class="ok">✓ {t}</p>'
def note(t): return f'<p class="mini-note">{t}</p>'
def prompt(label, t): return f'<div class="codewrap prompt"><span class="label">{label}</span><button type="button" class="copy-btn">복사</button><pre>{E(t)}</pre></div>'
def code(label, body): return f'<div class="codewrap code"><span class="label">{label}</span><button type="button" class="copy-btn">복사</button><pre>{body}</pre></div>'
def sample(summary, *blocks): return f'<details class="sample"><summary>{summary}</summary>{"".join(blocks)}</details>'
def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="daymap"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def steps(*items): return '<ol class="steps">' + "".join(f'<li><span class="st">{t}</span>{body}</li>' for t, body in items) + "</ol>"
def ol(*items): return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
def ul(*items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def page(n, eyebrow, today, sections, checks, scripts=(), inline=""):
    part = "공통" if n <= 4 else "팀 프로젝트"
    jump = "".join(f'<a href="#s{i}">{i}. {s[0]}</a>' for i, s in enumerate(sections, 1))
    body = "".join(f'<h2 id="s{i}">{i}. {s[0]}</h2>{s[1]}' for i, s in enumerate(sections, 1))
    prev = (f"lesson0{n-1}.html", f"{n-1}차시 · {TITLES[n-1]}")
    nxt = (f'<a class="next" href="lesson0{n+1}.html"><div class="dir">다음 →</div><div class="tt">{n+1}차시 · {TITLES[n+1]}</div></a>'
           if n + 1 in TITLES else '<a class="next" href="index.html"><div class="dir">다음 →</div><div class="tt">목차</div></a>')
    a, b = SPLIT[n]
    js = "".join(f'<script src="{s}"></script>{NL}' for s in scripts)
    if inline:
        js += f"<script>{NL}{inline}{NL}</script>{NL}"
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{n}차시 · {TITLES[n]} · 두근두근 급식실</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🍱</text></svg>">
<link rel="stylesheet" href="assets/style.css">
<link rel="stylesheet" href="assets/book.css">
</head>
<body>
<div class="topbar"><div class="inner">
  <a class="brand" href="index.html"><span class="chick">🍱</span> 두근두근 <span class="a">급식실</span></a>
  <span class="spacer"></span>
  <a class="home" href="index.html">← 목차</a>
  <span class="badge">학생용</span>
</div></div>
<div class="wrap">
<main>
  <span class="eyebrow">{part} · {n}차시 · {eyebrow}</span>
  <h1>{a} <span class="a">{b}</span></h1>
  <div class="under"></div>
  <div class="make-banner"><div class="t">🎯 오늘 하는 것</div>{ul(*today)}</div>
  {f'<p class="mini-note">완성 예시: <a href="samples/" target="_blank" rel="noopener">차시별 샘플 앱 ↗</a> ({n}차시 항목)</p>' if n in (2, 3, 4, 6) else ''}
  <nav class="jump" aria-label="{n}차시 순서">{jump}</nav>
  {body}
  <h2>🎒 오늘의 체크</h2>
  <ul class="checklist">{"".join(f"<li>{polite(c)}</li>" for c in checks)}</ul>
  <div class="pager">
    <a class="prev" href="{prev[0]}"><div class="dir">← 이전</div><div class="tt">{prev[1]}</div></a>
    {nxt}
  </div>
</main>
</div>
<footer class="foot">두근두근 급식실 · 학생용 웹 교재</footer>
{js}<script src="assets/copy.js"></script>
<script src="assets/check.js"></script>
</body>
</html>
'''


L2, L3, L4 = core_pages.build(page, ok, note, prompt, code, sample, table, steps, ol, ul, code_of, E, NL)

# ---------------- 5차시 · 한 파일 두 화면, 린 스타트업으로 프로젝트 시작 ----------------
MERGE = ("아래 두 코드(날짜별 급식, 자주 나온 메뉴)를 앱 하나로 합쳐 줘." + NL +
    "- 위쪽에 버튼 두 개를 두고, 누른 화면만 보이게 해 줘. 다른 페이지로 이동하지는 마." + NL +
    core_pages.ONEFILE)
L5 = page(5, "프로젝트 시작", [
    "친구 세 명에게 물어 팀이 풀 문제를 정합니다.",
    "첫 판에 넣을 것 하나와 예상 한 줄을 정하고, 종이 시안을 그립니다.",
], [
    ("린 스타트업", f'''
<p>이제 기능 설명은 끝났습니다. 오늘부터 팀 프로젝트를 <b>린 스타트업</b> 방식으로 진행합니다. 꼭 필요한 기능만 넣은 첫 판(<b>MVP</b>, 최소 기능 제품)을 빨리 만들고, 써 보고, 고치는 일을 반복합니다.</p>
<p>AI가 있으면 앱은 금방 만듭니다. 그래도 <b>누구에게 무엇이 필요한지</b>는 사람에게 물어보고, 쓰는 모습을 봐야 알 수 있습니다.</p>
{table(["단계", "하는 일", "차시"], [["문제 정의", "친구에게 묻고, 누구의 어떤 문제를 풀지 정한다", "5차시"], ["만들기", "MVP를 만들어 공개한다", "6차시"], ["측정하기", "다른 모둠이 쓰는 모습을 본다", "7차시"], ["배우기", "예상과 비교해 계속할지, 고칠지, 방향을 바꿀지 정한다", "7차시"], ["발표", "시연하며 배운 것을 말한다", "8차시"]])}'''),
    ("모둠과 갈래 정하기", f'''
{table(["갈래", "도울 일", "6차시 기본 예제"], [["식단 팀", "다시 먹고 싶은 반찬 알아보기", "반찬 밸런스 게임"], ["배식 팀", "반찬을 얼마나 담을지 안내하기", "담는 방식별 안내"], ["자유 팀", "모둠이 직접 고른 급식 문제", "날짜별 메뉴 보기"]])}
{table(["맡은 일", "하는 일"], [["저장소", "팀 GitHub 저장소와 배포"], ["요청", "AI에 보낼 요청문 작성"], ["시험", "예시 입력으로 앱 시험하기"], ["기록", "모둠 기록지와 제출"]])}
{ok("모둠 이름, 갈래, 맡은 일이 정해졌습니다.")}'''),
    ("친구 세 명에게 묻기", f'''
<p>1차시에 단 질문 댓글 가운데 하나를 고릅니다. 다른 모둠 친구 세 명에게 그런 일이 정말 있었는지 묻습니다.</p>
{table(["물어볼 말", "예시"], [["최근에 언제 그랬어?", "“반찬 양을 잘못 고른 적이 최근에 언제야?”"], ["그때 어떻게 했어?", "“그래서 남겼어, 더 받았어?”"]])}
{ol("우리가 만들 앱 이야기는 하지 않습니다. 들으면 좋다고 말해 주고 싶어집니다.", "답을 들은 그대로 한 줄씩 적습니다. 이름 대신 친구 1, 2, 3으로 적습니다.", "세 명 중 두 명 이상이 겪은 일이면 그 문제로 정합니다. 아니면 다른 질문으로 다시 묻습니다.")}
{table(["", "최근에 언제", "그때 어떻게 했나"], [["친구 1", "", ""], ["친구 2", "", ""], ["친구 3", "", ""]])}
{ok("친구 세 명의 답을 적었습니다.")}
{note("AI에게 학생인 척 답하게 하지 않습니다. 그럴듯한 말은 나오지만 우리 학교에서 정말 있었던 일은 아닙니다.")}'''),
    ("문제 정의", f'''
<p>들은 이야기로 팀 주제를 한 줄로 쓰고, 클래스룸 댓글로 답니다.</p>
{prompt("클래스룸 댓글", "우리 팀은 (누가) (언제) (무엇을) 하도록 돕는다. 친구 세 명 중 (  )명이 같은 일을 겪었다.")}'''),
    ("MVP와 예상 정하기", f'''
<p>앱을 연 사람이 가장 먼저 누를 버튼 하나만 정합니다.</p>
{table(["정할 것", "예시", "우리 팀"], [["사용자", "처음 보는 반찬 앞에 선 학생", ""], ["입력", "반찬과 담는 방식 고르기", ""], ["화면에 보일 것", "그 방식에 맞는 안내", ""]])}
<p>만들기 전에 <b>예상</b>을 한 줄 적어 둡니다. 7차시에 다른 모둠이 쓰는 모습과 견줍니다.</p>
{prompt("예상 한 줄", "처음 쓰는 친구 세 명 중 (  )명은 설명을 듣지 않고 (무엇을) 할 것이다.")}
{ok("예상 한 줄을 모둠 기록지에 적었습니다.")}'''),
    ("종이 시안 두 장", f'''
{ol("첫 장에는 앱을 처음 연 화면, 둘째 장에는 버튼을 누른 뒤의 화면을 그립니다.", "두 장을 겹쳐 놓고, 짝이 버튼을 짚으면 둘째 장을 보여 줍니다.")}
{prompt("① 프롬프트", "우리 앱을 사용할 사람은 [사람], 사용할 곳은 [장면]이야. 종이 시안에는 [버튼]이 있고 누르면 [결과]가 보여. 내가 그린 두 화면의 순서를 정리해 줘. 구현 전에 빠진 조건 한 가지만 물어봐 줘.")}
{ok("AI가 물은 빠진 조건 하나를 시안에 적었습니다.")}'''),
    ("한 파일에 두 화면 만들기 (선택)", f'''
<p>시간이 남거나 집에서 더 해 보고 싶을 때 합니다. 6차시는 새 폴더에서 시작하므로 하지 않아도 됩니다.</p>
<p>3차시의 ‘날짜별 급식’과 ‘자주 나온 메뉴’를 버튼으로 바꿔 보는 앱 하나로 합칩니다. 파일은 여전히 <code>index.html</code> 하나입니다.</p>
<p>아래 프롬프트를 복사하고, 그 밑에 3차시에 저장한 <code>date.html</code>과 <code>often.html</code>의 코드를 메모장에서 차례로 복사해 붙인 뒤 함께 보냅니다. 파일이 없으면 <a href="lesson03.html#s6">3차시</a>의 예시 코드를 씁니다.</p>
{prompt("① 프롬프트", MERGE)}
{sample("② AI가 준 코드 (예시)", code("index.html", code_of("examples/lesson05/index.html")))}
{ol("4차시 앱을 남겨 두려면 <code>index.html</code>을 복사해 <code>heart.html</code>로 이름을 바꿔 둡니다.", "메모장에서 <code>index.html</code>을 AI가 준 코드로 바꿔 저장하고, 새로고침해 확인합니다.", '마음에 들면 <code>lunch-app</code> 저장소에 올립니다(<a href="lesson03.html#upload">올리는 방법</a>).')}
{ok("위쪽 버튼으로 두 화면을 오가고, 화면을 바꾼 뒤 새로고침해도 앱이 그대로 열립니다.")}
{note("파일을 여러 개로 나누거나 주소가 바뀌는 방식으로 만들면, 바뀐 주소에서 새로고침할 때 GitHub Pages가 404를 낼 수 있습니다. 그래서 한 파일 안에서 화면만 바꿉니다.")}'''),
], [
    "모둠, 갈래, 맡은 일을 정했다.",
    "친구 세 명에게 묻고 답을 적었다.",
    "팀 주제 한 줄을 댓글로 달았다.",
    "MVP와 예상 한 줄을 적었다.",
    "종이 시안 두 장을 그렸다.",
])

# ---------------- 6차시 · 팀: 다음 화면과 한 사람 한 표 (슬라이드 5·6차시) ----------------
L6 = page(6, "만들기", [
    "팀 저장소와 팀 시트를 만듭니다.",
    "기본 예제를 내 컴퓨터에서 확인하고, 마음에 들면 팀 앱 주소로 공개합니다.",
    "참가 코드로 한 사람이 한 번만 제출하게 합니다.",
], [
    ("팀 저장소 만들기", f'''
{ol('저장소 담당이 <a href="https://github.com/new" target="_blank" rel="noopener">새 저장소 ↗</a>에서 <b>Public</b> 저장소를 만듭니다. 이름은 영어 소문자, 숫자, 하이픈(-)으로 적습니다.', "<b>Settings → Collaborators → Add people</b>에서 팀원의 GitHub Username을 넣어 초대합니다.", "팀원은 메일이나 GitHub 알림에서 초대를 수락합니다.")}
{ok("팀원 모두 팀 저장소를 열 수 있습니다.")}'''),
    ("팀 시트 만들기", f'''
<p>4차시에 <b>점검하기</b>를 성공한 팀원이 시트를 맡습니다.</p>
{ol("4차시처럼 새 시트를 만들고 A1~D1에 <b>시각 · 날짜 · 메뉴 · 참가 코드</b>를 적습니다.",
    "Apps Script에 아래 코드를 붙여 넣고 저장합니다.",
    "함수 목록에서 <code>makeCodes</code>를 골라 <b>실행</b>합니다. 권한 승인 창이 나오면 4차시처럼 승인합니다. <b>참가코드</b> 탭에 코드 30개가 생깁니다.",
    "<a href=\"lesson04.html#deploy\">4차시처럼</a> 웹 앱으로 배포하고 URL을 복사합니다. 액세스 권한은 이번에도 <b>모든 사용자</b>입니다.")}
{sample("Code.gs (참가 코드 포함)", code("Code.gs", code_of("examples/sheet/Code_v2.gs")))}
{core_pages.mistakes()}
<p>복사한 팀 시트의 웹 앱 URL을 붙여 넣고 점검합니다. 성공하면 아래 기본 예제와 프롬프트에 팀 주소가 들어갑니다.</p>
{core_pages.checker(' data-need="code"')}'''),
    ("기본 예제로 팀 앱 열기", f'''
{ol("바탕 화면에 <code>team-app</code> 폴더를 만들고, 우리 갈래의 기본 예제를 메모장에 붙여 넣어 그 안에 <code>index.html</code>로 저장합니다.",
    "<code>&lt;script&gt;</code> 위쪽의 <code>SHEET_URL</code> 줄에 팀 시트 주소가 들어 있는지 봅니다. <code>내_웹앱_ID</code>가 그대로 보이면 위의 점검하기를 먼저 합니다.",
    "<code>index.html</code>을 더블 클릭해 확인합니다.",
    '저장소 담당이 파일을 팀 저장소에 올리고(<a href="lesson02.html#d2">2차시 C</a>), <b>Settings → Pages</b>에서 <code>main</code>, <code>/ (root)</code>를 골라 <b>Save</b>를 누릅니다(<a href="lesson02.html#d3">2차시 D</a>).',
    "1~2분 뒤 <code>https://저장소담당Username.github.io/팀저장소/</code>를 엽니다.")}
{sample("식단 팀 · 반찬 밸런스 게임", code("index.html", code_of("examples/team/balance.html")))}
{sample("배식 팀 · 담는 방식별 안내", code("index.html", code_of("examples/team/portion.html")))}
{sample("자유 팀 · 날짜별 메뉴 보기", code("index.html", code_of("examples/team/menu_by_date.html")))}
{ok("팀 앱 주소에서 기본 예제가 열립니다.")}'''),
    ("우리 팀 기능 붙이기", f'''
<p>5차시 종이 시안의 버튼 하나만 요청합니다.</p>
<p>프롬프트 아래에 지금 <code>index.html</code> 코드를 붙여 함께 보냅니다.</p>
{prompt("① 프롬프트", "아래 index.html에 [우리 팀 기능]을 붙여 줘. [누구]가 [무엇]을 고르면 [다음 화면]을 보여 줘." + NL + "- 지금 있는 기능은 그대로 두고, 시트에 저장할 때는 코드에 있는 callSheet 함수를 써 줘." + NL + core_pages.ONEFILE)}
{CYCLE}
{ok("기존 기능과 새 기능이 모두 열립니다.")}
{note("팀 저장소에 올리는 사람은 한 명으로 정합니다. 같은 이름의 파일은 마지막에 올린 것으로 바뀝니다. 최신 파일이 필요하면 저장소에서 <code>index.html</code>을 열고 내려받기 버튼(<b>Download raw file</b>)을 누릅니다.")}'''),
    ("참가 코드로 한 번만", f'''
<p>식단 팀과 배식 팀이 합니다. 자유 팀은 제출 기능을 붙였을 때 합니다.</p>
{ol("참가코드 탭을 인쇄해 한 장씩 잘라 섞습니다.", "참가자는 코드 한 장을 직접 뽑습니다. 이름과 코드를 함께 적지 않습니다.", "같은 코드로 두 번 제출해 봅니다. 밸런스 게임은 <b>처음부터 다시</b>를 눌러 결승까지 다시 진행한 뒤 확정하고, 배식 안내는 <b>배식받기</b>에서 다시 제출합니다.")}
{ok("두 번째 제출은 “이 참가 코드는 오늘 이미 투표했습니다.”로 거부되고, 시트에는 한 줄만 남습니다.")}'''),
    ("예시 입력 기록", f'''
{table(["예시 입력", "기대한 화면", "실제 화면"], [["", "", ""], ["", "", ""]])}
{ok("예시 입력 하나와 기대한 화면, 실제 화면을 나란히 적었습니다.")}'''),
], [
    "팀원 모두 팀 저장소에 들어왔다.",
    "팀 시트와 참가 코드를 만들었다.",
    "팀 앱 주소에서 기본 예제가 열린다.",
    "우리 팀 기능을 붙였다.",
    "같은 참가 코드의 두 번째 제출이 거부되었다.",
], scripts=["assets/sheetcheck.js"])

# ---------------- 7차시 · 팀: 다른 모둠이 써 보기 (슬라이드 7차시) ----------------
L7 = page(7, "측정하고 배우기", [
    "다른 모둠이 설명 없이 우리 앱으로 과제를 해 봅니다.",
    "본 것을 예상과 비교해 계속할지, 고칠지, 방향을 바꿀지 정합니다.",
    "가장 먼저 멈춘 곳 하나를 고치고, 같은 입력으로 다시 확인합니다.",
], [
    ("과제 카드 만들기", f'''
{table(["적을 것", "예시"], [["앱 주소", "…github.io/팀저장소/"], ["과제 한 줄", "반찬 밸런스 게임을 끝까지 하고 확정하기"], ["시연용 참가 코드", "참가코드 탭의 코드 세 개(한 사람에 하나씩)"]])}'''),
    ("바꾸어 사용해 보기", f'''
{ol("짝 모둠과 과제 카드를 바꿉니다.", "만든 모둠은 설명하지 않고 지켜봅니다.", "멈춘 곳이 여럿이면 가장 먼저 멈춘 곳 하나를 기록합니다.", "다 쓴 뒤에 “이 앱이 있었으면 했던 때가 최근에 언제야?” 하고 묻고, 답을 그대로 적습니다.")}
{table(["적을 것", "예시", "우리 앱"], [["예상(5차시에 적은 그대로)", "세 명 중 두 명은 설명을 듣지 않고 확정까지 누를 것이다", ""], ["실제", "세 명 중 한 명만 확정, 두 명은 결승 다음 화면에서 멈춤", ""], ["있었으면 했던 때", "“어제 뭐 나왔는지 기억이 안 났을 때”", ""]])}'''),
    ("계속할까, 고칠까, 방향을 바꿀까", f'''
<p>모둠이 함께 하나를 고릅니다. 마음에 드는 것이 아니라 <b>본 것</b>으로 정합니다.</p>
{table(["본 것", "정할 것"], [["예상대로 썼고, 있었으면 했던 때도 말했다", "<b>계속하기</b>: 다음에 더할 기능 하나를 적는다"], ["쓰려고 했지만 중간에 멈췄다", "<b>고치기</b>: 가장 먼저 멈춘 곳 하나를 고친다"], ["잘 눌렀지만 언제 쓸지 떠올리지 못했다", "<b>방향 바꾸기</b>: 도울 사람, 상황, 버튼 가운데 하나를 바꾼다"]])}
{prompt("모둠 기록 한 줄", "우리는 (본 것) 때문에 (계속한다 / 고친다 / 방향을 바꾼다).")}
{ok("정한 것과 까닭을 한 줄로 적었습니다.")}
{note("방향을 바꾸는 것은 실패가 아닙니다. 다 다시 만들 시간이 없으면 무엇을 바꿀지만 적고 8차시에 발표합니다.")}'''),
    ("멈춘 곳 고치기", f'''
<p>고칠 곳 하나만 AI에게 말합니다. 멈춘 곳이 없었다면 다음으로 넘어갑니다.</p>
{prompt("① 프롬프트", "내 앱은 [예시 입력]일 때 [기대한 화면]이 나와야 하는데 실제로는 [실제 화면이나 Console의 오류 문구]가 나와." + NL + "- 원인을 짧게 알려 주고, 고친 index.html 전체 코드를 한 번에 줘.")}
<p>프롬프트 아래에 지금 <code>index.html</code> 코드를 붙여 함께 보냅니다.</p>
{note("오류 문구는 앱 화면에서 <b>F12</b>(크롬북은 <b>Ctrl+Shift+J</b>) → <b>Console</b>의 빨간 줄을 복사합니다.")}
{ol("고친 코드를 메모장에서 <code>index.html</code>에 저장하고, 멈췄던 입력을 그대로 다시 넣어 봅니다. 이미 제출한 참가 코드는 오늘 다시 쓸 수 없으니, 제출까지 다시 해 보려면 새 코드를 씁니다.", '고쳐졌으면 팀 저장소에 올립니다(<a href="lesson03.html#upload">올리는 방법</a>).')}
{ok("같은 입력에서 기대한 화면이 나옵니다.")}'''),
    ("건넬 것과 보관할 것", f'''
{table(["건넬 것", "보관할 것"], [["앱 주소", "참가 코드 전체 목록"], ["시연용 참가 코드", "시트 편집 권한"]])}'''),
], [
    "과제 카드를 만들어 짝 모둠과 바꾸었다.",
    "예상과 실제를 나란히 적었다.",
    "계속할지, 고칠지, 방향을 바꿀지 까닭과 함께 정했다.",
    "고친 뒤 같은 입력으로 다시 실행했다.",
])

# ---------------- 8차시 · 팀: 시연과 제출 (슬라이드 8차시) ----------------
L8 = page(8, "시연과 발표", [
    "예상과 달랐던 것까지 넣어 발표할 말을 준비합니다.",
    "짝 모둠과 동시에 시연합니다.",
    "앱 주소와 시연 입력을 제출합니다.",
    "프로젝트 보고서로 프로젝트 전체를 회고합니다.",
], [
    ("발표할 말 준비하기", f'''
{table(["순서", "예시"], [["처음 질문", "배식대 앞에서 양을 고르던 때가 생각났다."], ["도울 사람", "낯선 반찬 앞에서 양을 고르는 학생"], ["앱이 하는 일", "담는 방식을 고르면 그에 맞는 안내를 보여 준다."], ["예상과 달랐던 것", "세 명 중 두 명은 바로 쓸 줄 알았는데, 두 명이 제출 버튼을 찾지 못했다."], ["AI가 한 일, 우리가 확인한 일", "코드는 AI가 썼다. 같은 참가 코드로 두 번 제출되지 않는 것은 우리가 눌러 확인했다."]])}
<p>화면을 보지 않고 모둠에서 한 사람씩 말해 봅니다. 누가 발표해도 될 만큼 되면 준비가 끝난 것입니다.</p>
{prompt("① 프롬프트", "내가 쓴 발표 첫 문장은 [내 문장]이야. 시연으로 보여 줄 수 있는 말만 남기고 짧게 다듬어 줘.")}'''),
    ("짝 모둠과 시연하기", f'''
{ol("5차시에 정한 사람과 상황을 말합니다.", "예시 입력을 넣습니다.", "앱이 한 일을 화면으로 보여 줍니다.", "예상과 달랐던 것 하나와, 그래서 무엇을 정했는지 말합니다.")}'''),
    ("제출하기", f'''
{prompt("클래스룸 댓글", "팀 이름: " + NL + "앱 주소: " + NL + "저장소 주소: " + NL + "시연 입력: " + NL + "예상과 달랐던 것: " + NL + "맡은 일(누가 무엇을): ")}
{note("참가 코드 전체 목록은 제출하지 않습니다.")}'''),
    ("프로젝트 회고", f'''
<p><a href="https://forms.gle/TEzF3MMiygbpnenR8" target="_blank" rel="noopener">급식 웹앱 프로젝트 보고서 ↗</a>를 작성합니다. 프로젝트 이름, 주제를 고른 계기, 맡은 역할, 어려웠던 순간과 해결 방법, 배우고 느낀 점을 씁니다.</p>
{ok("프로젝트 보고서를 제출했습니다.")}'''),
], [
    "모둠원 누구나 발표할 말을 할 수 있다.",
    "짝 모둠과 시연하고 예상과 달랐던 것을 말했다.",
    "앱 주소와 시연 입력을 제출했다.",
    "프로젝트 보고서로 회고를 마쳤다.",
])

for n, text in ((2, L2), (3, L3), (4, L4), (5, L5), (6, L6), (7, L7), (8, L8)):
    (ROOT / f"lesson0{n}.html").write_text(text, encoding="utf-8")
print("2~8차시 생성 완료")
