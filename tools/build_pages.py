"""2~8차시 학생용 페이지를 만든다. 기준 코드는 examples/ 의 실행 확인한 파일을 그대로 넣는다.
교재에는 따라 할 절차와 완료 기준만 둔다(판단·성찰 질문은 교사가 말로 한다).
사용: python3 tools/build_pages.py   (dglunch 폴더에서)"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import core_pages  # noqa: E402

NL = chr(10)
E = lambda s: html.escape(s, quote=False)
code_of = lambda p: E((ROOT / p).read_text(encoding="utf-8").rstrip())

TITLES = {
    1: "이 데이터가 있다면 우리가 어떤 문제를 해결할 수 있을까?",
    2: "바이브 코딩으로 하트 투표 앱 만들기",
    3: "API로 우리 학교 급식 불러오기",
    4: "구글 시트에 하트 저장하기",
    5: "어떤 문제를 골라 누구를 돕고, 첫 화면에는 무엇이 필요할까?",
    6: "고르면 다음 화면에는 무엇이 나와야 할까?",
    7: "다른 모둠이 써 보면 예상대로 될까?",
    8: "처음 고른 급식 문제를 우리 팀은 앱에 어떻게 담았을까?",
}
SPLIT = {2: ("바이브 코딩으로", "하트 투표 앱 만들기"),
         3: ("API로", "우리 학교 급식 불러오기"),
         4: ("구글 시트에", "하트 저장하기"),
         5: ("어떤 문제를 골라 누구를 돕고,", "첫 화면에는 무엇이 필요할까?"),
         6: ("고르면 다음 화면에는", "무엇이 나와야 할까?"),
         7: ("다른 모둠이 써 보면", "예상대로 될까?"),
         8: ("처음 고른 급식 문제를", "우리 팀은 앱에 어떻게 담았을까?")}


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
  {f'<p class="mini-note">완성 예시: <a href="samples/" target="_blank" rel="noopener">차시별 샘플 앱 ↗</a> (왼쪽 메뉴에서 {n}차시)</p>' if n in (2, 3, 4, 6) else ''}
  <nav class="jump" aria-label="{n}차시 순서">{jump}</nav>
  {body}
  <h2>🎒 오늘의 체크</h2>
  <ul class="checklist">{"".join(f"<li>{c}</li>" for c in checks)}</ul>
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

# ---------------- 5차시 · 팀: 문제와 첫 화면 (슬라이드 3·4차시) ----------------
L5 = page(5, "문제와 첫 화면", [
    "모둠과 갈래, 맡은 일을 정합니다.",
    "팀 주제 한 줄과 첫 기능 하나를 정합니다.",
    "종이 시안 두 장을 그리고 팀 저장소를 만듭니다.",
    "GitHub Pages로 팀 소개 페이지를 공개합니다.",
], [
    ("모둠과 갈래 정하기", f'''
{table(["갈래", "도울 일", "6차시 기본 예제"], [["식단 팀", "다시 먹고 싶은 반찬 알아보기", "반찬 월드컵"], ["배식 팀", "반찬을 얼마나 담을지 안내하기", "담는 방식별 안내"], ["자유 팀", "모둠이 직접 고른 급식 문제", "날짜별 메뉴 보기"]])}
{table(["맡은 일", "하는 일"], [["저장소", "팀 GitHub 저장소와 배포"], ["요청", "AI에 보낼 요청문 쓰기"], ["시험", "예시 입력으로 앱 시험하기"], ["기록", "모둠 기록지와 제출"]])}
{ok("모둠 이름, 갈래, 맡은 일이 정해졌습니다.")}'''),
    ("팀 주제 한 줄", f'''
<p>1차시에 단 문제 정의 댓글 가운데 하나를 골라 팀 주제로 다듬고, 클래스룸 댓글로 답니다.</p>
{prompt("클래스룸 댓글", "우리 팀은 (누가) (언제) (무엇을) 하도록 돕는다.")}'''),
    ("첫 기능 하나", f'''
<p>앱을 연 사람이 가장 먼저 누를 버튼 하나만 정합니다.</p>
{table(["정할 것", "예시", "우리 팀"], [["사용자", "처음 보는 반찬 앞에 선 학생", ""], ["입력", "반찬과 담는 방식 고르기", ""], ["화면에 보일 것", "그 방식에 맞는 안내", ""]])}'''),
    ("종이 시안 두 장", f'''
{ol("첫 장에는 앱을 처음 연 화면, 둘째 장에는 버튼을 누른 뒤의 화면을 그립니다.", "두 장을 겹쳐 놓고, 짝이 버튼을 짚으면 둘째 장을 보여 줍니다.")}
{prompt("① 프롬프트", "우리 앱을 쓸 사람은 [사람], 사용할 곳은 [장면]이야. 종이 시안에는 [버튼]이 있고 누르면 [결과]가 보여. 내가 그린 두 화면의 순서를 정리해 줘. 구현 전에 빠진 조건 한 가지만 물어봐 줘.")}
{ok("AI가 물은 빠진 조건 하나를 시안에 적었습니다.")}'''),
    ("팀 저장소 만들기", f'''
{ol('저장소 담당이 <a href="https://github.com/new" target="_blank" rel="noopener">새 저장소 ↗</a>에서 팀 이름으로 <b>Public</b> 저장소를 만듭니다.', "<b>Settings → Collaborators → Add people</b>에서 팀원의 GitHub Username을 넣어 초대합니다.", "팀원은 메일이나 GitHub 알림에서 초대를 수락합니다.")}
{ok("팀원 모두 팀 저장소에서 파일을 고칠 수 있습니다.")}'''),
    ("팀 소개 페이지 (GitHub Pages)", f'''
<p>GitHub Pages는 저장소의 <code>index.html</code>을 웹페이지로 공개합니다. 팀 소개 페이지를 만들어 팀 앱으로 가는 입구로 사용합니다.</p>
{prompt("① 프롬프트", "우리 팀 소개 웹페이지를 HTML 파일 하나(index.html)로 만들어 줘. 조건:" + NL + "- 외부 설치 없이 브라우저에서 바로 열려야 해 (CSS를 파일 안에 포함)." + NL + "- 팀 이름은 [팀 이름], 팀 주제는 [팀 주제 한 줄]이야." + NL + "- 팀원 역할 [맡은 일 목록]을 카드로 보여 줘. 실명 대신 역할만 적어." + NL + "- 큰 버튼 하나로 우리 팀 앱 [앱 주소]로 가게 해 줘. 아직 주소가 없으면 ‘준비 중’으로 써 줘." + NL + "- 따뜻한 톤, 큰 글씨, 한국어. 완성된 index.html 전체 코드를 한 번에 줘.")}
{ol("팀 저장소에서 <b>Add file → Create new file</b>을 누르고, 파일 이름 <code>index.html</code>에 AI가 준 코드를 붙여 넣어 커밋합니다.", "<b>Settings → Pages</b>에서 Branch를 <code>main</code>으로 고르고 <b>Save</b>를 누릅니다.", "1~2분 뒤 <code>https://내Username.github.io/팀저장소이름/</code>을 엽니다.")}
{ok("팀 소개 페이지가 열립니다. 6차시에 팀 앱을 배포하면 버튼의 주소를 고칩니다.")}'''),
], [
    "모둠, 갈래, 맡은 일을 정했다.",
    "팀 주제 한 줄을 댓글로 달았다.",
    "종이 시안 두 장을 그렸다.",
    "팀원 모두 팀 저장소에 들어왔다.",
    "팀 소개 페이지를 GitHub Pages로 공개했다.",
])

# ---------------- 6차시 · 팀: 다음 화면과 한 사람 한 표 (슬라이드 5·6차시) ----------------
L6 = page(6, "다음 화면", [
    "팀 시트와 팀 앱을 준비합니다.",
    "갈래별 기본 예제에서 시작해 우리 팀 기능을 붙입니다.",
    "참가 코드로 한 사람이 한 번만 제출하게 합니다.",
], [
    ("팀 시트와 팀 앱 준비", f'''
{ol("저장소 담당은 4차시처럼 새 시트를 만들고 1행에 <b>시각 · 날짜 · 메뉴 · 참가 코드</b>를 적습니다.",
    "Apps Script에 아래 코드를 붙여 넣고 저장한 뒤, 함수 목록에서 <code>makeCodes</code>를 골라 <b>실행</b>합니다. <b>참가코드</b> 탭에 코드 30개가 생깁니다.",
    "4차시처럼 웹 앱으로 배포하고 URL을 복사합니다.",
    "팀 저장소로 Streamlit에 <b>Create app</b>을 하고, <b>Settings → Secrets</b>에 <code>SHEET_URL</code>을 넣습니다.")}
{sample("Code.gs (참가 코드 포함)", code("Code.gs", code_of("examples/sheet/Code_v2.gs")))}'''),
    ("갈래별 기본 예제", f'''
<p>우리 갈래의 기본 예제를 팀 저장소의 <code>app.py</code>로 만들고, <code>requirements.txt</code>에 <code>requests</code>를 적어 배포합니다.</p>
{sample("식단 팀 · 반찬 월드컵", code("app.py", code_of("examples/team/worldcup.py")))}
{sample("배식 팀 · 담는 방식별 안내", code("app.py", code_of("examples/team/portion.py")))}
{sample("자유 팀 · 날짜별 메뉴 보기", code("app.py", code_of("examples/team/menu_by_date.py")))}
{ok("팀 앱 주소에서 기본 예제가 열립니다.")}'''),
    ("우리 팀 기능 붙이기", f'''
<p>5차시 종이 시안의 버튼 하나만 요청합니다.</p>
{prompt("① 프롬프트", "지금 app.py의 기능은 남겨 줘. [우리 팀 기능]을 붙여 줘. [누구]가 [무엇]을 고르면 [다음 화면]을 보여 줘. 저장소 주소는 비밀 금고의 SHEET_URL이야. app.py 전체 코드를 한 번에 줘.")}
{ok("기존 기능과 새 기능이 모두 열립니다.")}'''),
    ("참가 코드로 한 번만", f'''
{ol("참가코드 탭을 인쇄해 한 장씩 잘라 섞습니다.", "참가자는 코드 한 장을 직접 뽑습니다. 이름과 코드를 함께 적지 않습니다.", "같은 코드로 두 번 제출해 봅니다.")}
{ok("두 번째 제출은 “이 참가 코드는 오늘 이미 투표했습니다.”로 거부되고, 시트에는 한 줄만 남습니다.")}'''),
    ("예시 입력 기록", f'''
{table(["예시 입력", "기대한 화면", "실제 화면"], [["", "", ""], ["", "", ""]])}
{ok("예시 입력 하나와 기대한 화면, 실제 화면을 나란히 적었습니다.")}'''),
], [
    "팀 시트와 참가 코드를 만들었다.",
    "팀 앱을 배포하고 SHEET_URL을 넣었다.",
    "우리 팀 기능을 붙였다.",
    "같은 참가 코드의 두 번째 제출이 거부되었다.",
])

# ---------------- 7차시 · 팀: 다른 모둠이 써 보기 (슬라이드 7차시) ----------------
L7 = page(7, "사용 시험", [
    "다른 모둠이 설명 없이 우리 앱으로 과제를 해 봅니다.",
    "가장 먼저 멈춘 곳 하나를 고칩니다.",
    "같은 입력으로 다시 실행해 확인합니다.",
], [
    ("과제 카드 만들기", f'''
{table(["적을 것", "예시"], [["앱 주소", "…streamlit.app"], ["과제 한 줄", "반찬 월드컵을 끝까지 하고 확정하기"], ["시연용 참가 코드", "참가코드 탭의 코드 하나"]])}'''),
    ("바꾸어 써 보기", f'''
{ol("짝 모둠과 과제 카드를 바꿉니다.", "만든 모둠은 설명하지 않고 지켜봅니다.", "멈춘 곳이 여럿이면 가장 먼저 멈춘 곳 하나를 기록합니다.")}
{table(["적을 것", "예시", "우리 앱"], [["예상", "설명 없이 확정까지 누른다", ""], ["실제", "결승 다음 화면에서 멈춤", ""], ["고칠 곳", "확정 버튼 위의 안내 한 줄", ""]])}'''),
    ("멈춘 곳 고치기", f'''
{prompt("① 프롬프트", "내 앱은 [예시 입력]일 때 [기대한 화면]이 나와야 하는데 실제로는 [실제 화면이나 오류 문구]가 나와. 아래에 관련 코드를 붙일게. 원인이 될 줄을 짚고 그 부분만 고쳐 줘.")}
{ol("고친 <code>app.py</code>를 팀 저장소에 커밋합니다.", "멈췄던 입력을 그대로 다시 넣어 실행합니다.")}
{ok("같은 입력에서 기대한 화면이 나옵니다.")}'''),
    ("건넬 것과 보관할 것", f'''
{table(["건넬 것", "보관할 것"], [["앱 주소", "시트 주소(Secrets에만)"], ["시연용 참가 코드", "참가 코드 전체 목록"]])}'''),
], [
    "과제 카드를 만들어 짝 모둠과 바꾸었다.",
    "가장 먼저 멈춘 곳 하나를 기록했다.",
    "고친 뒤 같은 입력으로 다시 실행했다.",
])

# ---------------- 8차시 · 팀: 시연과 제출 (슬라이드 8차시) ----------------
L8 = page(8, "시연과 발표", [
    "발표 첫 문장을 씁니다.",
    "짝 모둠과 동시에 시연합니다.",
    "앱 주소와 시연 입력을 제출합니다.",
], [
    ("발표 첫 문장", f'''
{table(["순서", "예시"], [["처음 질문", "배식대 앞에서 양을 고르던 때가 생각났다."], ["도울 사람", "낯선 반찬 앞에서 양을 고르는 학생"], ["앱이 하는 일", "담는 방식을 고르면 그에 맞는 안내를 보여 준다."]])}
{prompt("① 프롬프트", "내가 쓴 발표 첫 문장은 [내 문장]이야. 시연으로 보여 줄 수 있는 말만 남기고 짧게 다듬어 줘.")}'''),
    ("짝 모둠과 시연하기", f'''
{ol("5차시에 정한 사람과 상황을 말합니다.", "예시 입력을 넣습니다.", "앱이 한 일을 화면으로 보여 줍니다.")}'''),
    ("제출하기", f'''
{prompt("클래스룸 댓글", "팀 이름: " + NL + "앱 주소: " + NL + "저장소 주소: " + NL + "시연 입력: " + NL + "맡은 일(누가 무엇을): ")}
{note("시트 주소와 참가 코드 전체 목록은 제출하지 않습니다.")}'''),
], [
    "발표 첫 문장을 다듬었다.",
    "짝 모둠과 시연했다.",
    "앱 주소와 시연 입력을 제출했다.",
])

for n, text in ((2, L2), (3, L3), (4, L4), (5, L5), (6, L6), (7, L7), (8, L8)):
    (ROOT / f"lesson0{n}.html").write_text(text, encoding="utf-8")
print("2~8차시 생성 완료")
