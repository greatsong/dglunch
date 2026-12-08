"""1차시 4~6절(GitHub 가입·첫 앱 공개·제출)을 단계별 화면 예시와 함께 만들어 lesson01.html에 끼워 넣는다.
화면 예시는 실제 화면의 버튼·입력칸 이름을 그대로 옮긴 그림(HTML 글자)이다. 확대해도 선명하고 화면 읽기 프로그램이 읽는다.
사용: python3 tools/lesson01_guide.py   (dglunch 폴더에서)"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
E = lambda t: html.escape(t, quote=False)


def mock(url, inner, cls="gh"):
    import re
    label = re.sub(r"<[^>]+>", "", url)
    return (f'<figure class="mock {cls}" aria-label="{label} 화면 예시"><div class="bar"><i></i><i></i><i></i>'
            f'<span class="url">{url}</span></div><div class="screen">{inner}</div></figure>')


def hl(n, html):
    return f'<span class="hl" data-n="{n}" style="display:inline-block">{html}</span>'


def field(label, value="", n=None):
    box = f'<div class="box">{value}</div>'
    return f'<div class="f"><label>{label}</label>{hl(n, box) if n else box}</div>'


def btn(text, cls="", n=None):
    b = f'<span class="btn {cls}">{text}</span>'
    return hl(n, b) if n else b


def step(say, screen):
    return f'<div class="gstep"><div class="say">{say}</div>{screen}</div>'


def num(n):
    return f'<span class="num">{n}</span>'


def stage(n, title, *steps, opened=False):
    return (f'<details{" open" if opened else ""}><summary><span class="n">{n}</span>{title}</summary>'
            f'<div class="gbody">{"".join(steps)}</div></details>')


# ---------- 4. 계정 만들기 ----------
gh_signup = stage("A", "GitHub 가입하기",
    step(f'<p>{num(1)}새 탭에서 <a href="https://github.com/signup" target="_blank" rel="noopener">github.com/signup</a>을 엽니다.</p>'
         f'<p>{num(2)}<b class="k">Email</b>에 지금 열어 볼 수 있는 메일 주소를 적습니다.</p>'
         f'<p>{num(3)}<b class="k">Password</b>에 비밀번호를 적습니다.</p>'
         f'<p>{num(4)}<b class="k">Username</b>에 영어로 된 내 사용자 이름을 적습니다. 학번과 실명은 넣지 않습니다.</p>'
         f'<p>{num(5)}<b class="k">Continue</b>(또는 <b class="k">Create account</b>)를 누릅니다.</p>',
         mock("github.com/signup", '<div class="h">Sign up to GitHub</div>'
              + field("Email", "내메일@gmail.com", 2) + field("Password", "••••••••", 3)
              + field("Username", "dg-lunch-0123", 4) + btn("Continue ›", "dark", 5))),
    step(f'<p>{num(6)}본인 확인 퍼즐이 나오면 화면 안내대로 풉니다.</p>'
         f'<p>{num(7)}메일함에서 GitHub가 보낸 메일을 열고, <b class="k">인증 코드</b>를 가입 화면에 입력합니다.</p>'
         '<p class="mini-note">메일이 없으면 스팸함을 보고, 다시 보냈다면 가장 최근 메일을 엽니다.</p>',
         mock("github.com/account_verifications", '<div class="h">Confirm your email address</div>'
              '<p class="muted">We sent a code to 내메일@gmail.com</p>'
              + field("Enter code", "1 2 3 4 5 6 7 8", 7) + btn("Continue", "dark"))),
    step(f'<p>{num(8)}가입이 끝나면 오른쪽 위 동그란 프로필 그림을 누릅니다.</p>'
         f'<p>{num(9)}맨 위에 보이는 <b class="k">내 Username</b>을 공책에 적어 둡니다. 배포할 때 다시 사용합니다.</p>',
         mock("github.com", '<div class="row" style="justify-content:flex-end">' + hl(8, '<span class="tag">👤</span>') + '</div>'
              '<div class="menu" style="margin-left:auto">' + hl(9, '<div><b>dg-lunch-0123</b></div>') + '<div class="muted">Your profile</div><div class="muted">Your repositories</div><div class="muted">Sign out</div></div>')),
    opened=True)

account = f'''  <!-- 4 -->
  <h2 id="account">4. GitHub 가입하기</h2>
  <p><b>GitHub</b>는 내 코드를 보관하는 곳입니다. 같은 곳의 <b>GitHub Pages</b>가 그 코드를 앱 주소로 공개해 주므로, 가입은 GitHub 하나만 합니다. 새 탭에서 진행합니다.</p>
  <p class="ok">✓ GitHub 오른쪽 위 프로필 메뉴에 내 Username이 보입니다.</p>
  <p>바로 따라 하기 어렵다면 아래 단계를 펼쳐 화면과 비교하며 진행합니다.</p>
  <div class="guide">{gh_signup}</div>

'''
# ---------- 5. 첫 앱 배포 ----------
repo = stage("B", "GitHub에 저장소 만들기",
    step(f'<p>{num(1)}새 탭에서 <a href="https://github.com/new" target="_blank" rel="noopener">github.com/new</a>를 엽니다.</p>'
         f'<p>{num(2)}<b class="k">Owner</b>가 내 Username인지 봅니다.</p>'
         f'<p>{num(3)}<b class="k">Repository name</b>에 <code>lunch-app</code>을 적습니다.</p>'
         f'<p>{num(4)}공개 범위는 <b class="k">Public</b>을 고릅니다. 나머지 항목은 그대로 둡니다.</p>'
         f'<p>{num(5)}아래 <b class="k">Create repository</b>를 누릅니다.</p>',
         mock("github.com/new", '<div class="h">Create a new repository</div>'
              '<div class="row">' + hl(2, '<div class="f" style="margin:0"><label>Owner</label><div class="box">dg-lunch-0123 ▾</div></div>')
              + '<span style="font-size:22px">/</span>' + hl(3, '<div class="f" style="margin:0"><label>Repository name</label><div class="box">lunch-app</div></div>') + '</div>'
              '<div style="margin:14px 0">' + hl(4, '<span class="btn">◉ Public</span>') + '<span class="btn muted">○ Private</span></div>'
              + btn("Create repository", "green", 5))))

newfile = stage("C", "main.py 파일 만들기",
    step(f'<p>{num(1)}빈 저장소 화면의 <b class="k">Quick setup</b> 아래 문장에서 <b class="k">creating a new file</b>을 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app", '<div class="h">dg-lunch-0123 / lunch-app</div><p><b>Quick setup</b></p>'
              '<p class="muted">Get started by ' + hl(1, '<span style="color:#0969da;font-weight:800">creating a new file</span>') + ' or uploading an existing file.</p>')),
    step(f'<p>{num(2)}파일 이름 칸에 <code>main.py</code>를 적습니다.</p>'
         f'<p>{num(3)}아래 편집 칸에 세 줄을 붙여 넣습니다.</p>'
         f'<p>{num(4)}오른쪽 위 <b class="k">Commit changes...</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/new/main", '<div class="row">lunch-app / ' + hl(2, '<span class="box" style="border:1px solid #c9ccd6;border-radius:6px;padding:4px 10px;background:#fff">main.py</span>')
              + '<span style="margin-left:auto">' + btn("Commit changes...", "green", 4) + '</span></div>'
              '<div style="margin-top:12px">' + hl(3, '<div class="editor">import streamlit as st\nst.title("두근두근 급식실")\nst.write("오늘 우리 학교 점심")</div>') + '</div>')),
    step(f'<p>{num(5)}작은 창이 표시되면 그대로 아래 <b class="k">Commit changes</b>를 한 번 더 누릅니다.</p>'
         f'<p>{num(6)}저장소 첫 화면에 <code>main.py</code>가 보이면 됩니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app", '<div class="h">Commit changes</div>' + field("Commit message", "Create main.py")
              + btn("Commit changes", "green", 5) + '<div style="margin-top:14px">' + hl(6, '<div class="file">📄 main.py</div>') + '</div>')))

STARTER = (ROOT / "starter" / "index.html").read_text(encoding="utf-8").rstrip()

opener = stage("D", "index.html 파일 넣기",
    step(f'<p>{num(1)}저장소 첫 화면에서 <b class="k">Add file → Create new file</b>을 누릅니다.</p>'
         f'<p>{num(2)}파일 이름 칸에 <code>index.html</code>을 적습니다.</p>'
         f'<p>{num(3)}위 <b class="k">index.html … 펼쳐서 복사하기</b>를 펼치고 <b class="k">복사</b>를 눌러 편집 칸에 붙여 넣습니다. 고치지 않습니다.</p>'
         f'<p>{num(4)}<b class="k">Commit changes...</b> → <b class="k">Commit changes</b>를 누릅니다.</p>'
         '<p class="mini-note">맨 위의 <code>---</code> 두 줄도 그대로 둡니다. 붙여 넣기가 어려우면 <a href="starter/index.html" download>index.html 받기</a>로 받은 파일을 <b>Add file → Upload files</b>로 올립니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/new/main", '<div class="row">lunch-app / ' + hl(2, '<span class="box" style="border:1px solid #c9ccd6;border-radius:6px;padding:4px 10px;background:#fff">index.html</span>')
              + '<span style="margin-left:auto">' + btn("Commit changes...", "green", 4) + '</span></div>'
              '<div style="margin-top:12px">' + hl(3, '<div class="editor">---\n---\n&lt;!doctype html&gt;\n&lt;html lang="ko"&gt;\n…</div>') + '</div>')),
    step(f'<p>{num(5)}저장소 첫 화면에 <code>index.html</code>과 <code>main.py</code>가 나란히 보이면 됩니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app", hl(5, '<div class="file">📄 index.html</div><div class="file">📄 main.py</div>'))))

pages_on = stage("E", "GitHub Pages 켜기",
    step(f'<p>{num(1)}저장소 위쪽 메뉴의 <b class="k">Settings</b>(톱니바퀴)를 누릅니다.</p>'
         f'<p>{num(2)}왼쪽 목록의 <b class="k">Pages</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/settings", '<div class="row"><span class="muted">Code</span><span class="muted">Issues</span>' + hl(1, '<span class="btn">⚙ Settings</span>') + '</div>'
              '<div class="menu" style="margin-top:10px"><div class="muted">General</div><div class="muted">Code and automation</div>' + hl(2, '<div><b>Pages</b></div>') + '</div>')),
    step(f'<p>{num(3)}<b class="k">Source</b>가 <b class="k">Deploy from a branch</b>인지 봅니다.</p>'
         f'<p>{num(4)}<b class="k">Branch</b>에서 <code>main</code>, 옆 칸은 <code>/ (root)</code>를 고릅니다.</p>'
         f'<p>{num(5)}<b class="k">Save</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/settings/pages", '<div class="h">GitHub Pages</div>' + field("Source", "Deploy from a branch", 3)
              + '<div class="row">' + hl(4, '<span class="btn">main ▾</span><span class="btn">/ (root) ▾</span>') + btn("Save", "", 5) + '</div>')),
    step(f'<p>{num(6)}1~2분 기다렸다가 새로고침합니다. 위쪽에 <b class="k">Your site is live at</b>이 나오면 <b class="k">Visit site</b>를 누릅니다.</p>'
         f'<p>{num(7)}처음 열 때 30초쯤 준비한 뒤 두 문장이 보이면 끝입니다. 주소는 <code>https://내Username.github.io/lunch-app/</code>입니다.</p>'
         '<p class="mini-note">404 화면이 나오면 1~2분 더 기다립니다. 그래도 같으면 저장소가 Public인지, <code>index.html</code>이 저장소 첫 화면에 있는지 봅니다.</p>',
         mock("dg-lunch-0123.github.io/lunch-app/", '<div class="app"><h1>두근두근 급식실</h1><p>오늘 우리 학교 점심</p></div>', "")))

first_app = f'''  <!-- 5 -->
  <h2 id="first-app">5. 세 줄짜리 첫 앱 공개하기</h2>
  <div class="codewrap code"><span class="label">main.py</span><button type="button" class="copy-btn">복사</button><pre>import streamlit as st
st.title("두근두근 급식실")
st.write("오늘 우리 학교 점심")</pre></div>
  <details class="sample"><summary>index.html (앱을 여는 파일 · 고치지 않음) 펼쳐서 복사하기</summary><div class="codewrap code"><span class="label">index.html</span><button type="button" class="copy-btn">복사</button><pre>{E(STARTER)}</pre></div></details>
  <ol>
    <li>GitHub에 <code>lunch-app</code> 저장소(Public)를 만들고, <code>main.py</code>에 위 세 줄을 넣어 저장합니다.</li>
    <li>같은 저장소에 <code>index.html</code>을 만들고 위 상자의 내용을 그대로 붙여 넣어 저장합니다.</li>
    <li><b>Settings → Pages</b>에서 Branch <code>main</code> · <code>/ (root)</code> → <b>Save</b>를 누르고 1~2분 기다립니다.</li>
  </ol>
  <p class="ok">✓ <code>github.io/lunch-app/</code>으로 끝나는 주소에 “두근두근 급식실”과 “오늘 우리 학교 점심”이 보입니다.</p>
  <p class="mini-note"><code>index.html</code>은 내 <code>main.py</code>를 브라우저 안의 파이썬(stlite)으로 실행합니다. 저장소는 누구나 볼 수 있으니 이름 · 학번 · 비밀번호는 코드에 적지 않습니다.</p>
  <div class="guide">{repo}{newfile}{opener}{pages_on}</div>

'''

submit_guide = stage("F", "앱 주소 제출하기",
    step(f'<p>{num(1)}내 앱 화면에서 브라우저 주소창을 누르고 주소 전체를 복사합니다.</p>'
         f'<p>{num(2)}구글 클래스룸 과제를 열고 댓글 칸에 붙여 넣어 게시합니다.</p>',
         mock(hl(1, '<span>https://dg-lunch-0123.github.io/lunch-app/</span>'), '<div class="app"><h1>두근두근 급식실</h1><p>오늘 우리 학교 점심</p></div>', "")),
    step('<p class="mini-note">파일 목록이 보이는 <code>github.com/…</code> 주소가 아니라, 앱 제목이 보이는 <code>github.io/…</code> 탭의 주소를 복사합니다.</p>',
         mock("classroom.google.com", '<div class="h">1차시 과제</div>' + field("수업 댓글 추가", "https://dg-lunch-0123.github.io/lunch-app/", 2) + btn("게시"), "")))

submit = f'''  <!-- 6 -->
  <h2 id="submit">6. 과제 제출</h2>
  <p>브라우저 주소창의 내 앱 주소를 복사해 구글 클래스룸 과제에 댓글로 답니다.</p>
  <p class="ok">✓ 댓글에 <code>https://…github.io/lunch-app/</code> 주소가 있습니다.</p>
  <div class="guide">{submit_guide}</div>

'''

p = ROOT / "lesson01.html"
s = p.read_text(encoding="utf-8")
a = s.index("  <!-- 4 -->")
b = s.index("  <h2>🎒 오늘의 체크</h2>")
s = s[:a] + account + first_app + submit + s[b:]
p.write_text(s, encoding="utf-8")
print("1차시 단계별 안내 반영")
