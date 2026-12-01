"""1차시 4~6절(계정 만들기·첫 앱 배포·제출)을 단계별 화면 예시와 함께 만들어 lesson01.html에 끼워 넣는다.
화면 예시는 실제 화면의 버튼·입력칸 이름을 그대로 옮긴 그림(HTML 글자)이다. 확대해도 선명하고 화면 읽기 프로그램이 읽는다.
사용: python3 tools/lesson01_guide.py   (dglunch 폴더에서)"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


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

st_signup = stage("B", "Streamlit 가입하기",
    step(f'<p>{num(1)}새 탭에서 <a href="https://share.streamlit.io/" target="_blank" rel="noopener">share.streamlit.io</a>를 엽니다.</p>'
         f'<p>{num(2)}<b class="k">Continue to sign-in</b>을 누릅니다.</p>',
         mock("share.streamlit.io", '<div class="h">Streamlit Community Cloud</div><p class="muted">A place for the community to publicly share Streamlit apps and learn from each other!</p>'
              + btn("Continue to sign-in", "red", 2), "")),
    step(f'<p>{num(3)}처음이면 로그인 창 맨 아래의 <b class="k">Sign up</b>을 누릅니다.</p>',
         '<figure class="mock"><div class="bar"><i></i><i></i><i></i><span class="url">share.streamlit.io · 실제 화면</span></div><div class="screen"><img src="assets/img/streamlit-sign-in.png" alt="Streamlit 로그인 창. 맨 아래에 Sign up 링크가 있다." width="785" height="832" loading="lazy"></div></figure>'),
    step(f'<p>{num(4)}가입 방법 가운데 <b class="k">Continue with GitHub</b>를 누릅니다.</p>'
         f'<p>{num(5)}GitHub 로그인 창이 나오면 A에서 만든 계정으로 로그인하고 <b class="k">Authorize</b>를 누릅니다.</p>',
         '<figure class="mock"><div class="bar"><i></i><i></i><i></i><span class="url">share.streamlit.io · 실제 화면</span></div><div class="screen"><img src="assets/img/streamlit-sign-up.png" alt="Streamlit 가입 창의 Continue with GitHub 버튼" width="745" height="404" loading="lazy"></div></figure>'),
    step(f'<p>{num(6)}처음 가입하면 정보 입력 양식이 나옵니다. <b class="k">Primary email</b>을 확인하고 필수 항목을 채웁니다.</p>'
         f'<p>{num(7)}맨 아래 <b class="k">Continue</b>를 누릅니다.</p>',
         mock("share.streamlit.io/signup", '<div class="h">Set up your account</div>' + field("Primary email", "내메일@gmail.com", 6)
              + field("First name", "") + field("How will you use Streamlit?", "Learning") + btn("Continue", "red", 7), "")),
    step(f'<p>{num(8)}왼쪽 위에 <b class="k">Workspaces</b>가 보이면 가입이 끝난 것입니다.</p>',
         mock("share.streamlit.io", '<div class="row">' + hl(8, '<span class="btn">Workspaces ▾</span>') + '<span class="muted" style="margin-left:auto">Create app</span></div>'
              '<p class="muted" style="margin-top:14px">My apps</p>', "")))

connect = stage("C", "Streamlit과 GitHub 연결하기",
    step(f'<p>{num(1)}왼쪽 위 <b class="k">Workspaces</b>를 누릅니다.</p>'
         f'<p>{num(2)}<b class="k">Connect GitHub account</b>를 누릅니다.</p>'
         '<p class="mini-note">처음부터 Workspaces 자리에 내 Username이 보이면 이 단계는 건너뜁니다.</p>',
         mock("share.streamlit.io", hl(1, '<span class="btn">Workspaces ⚠ ▾</span>')
              + '<div class="menu" style="margin-top:10px">' + hl(2, '<div><b>Connect GitHub account</b></div>') + '</div>', "")),
    step(f'<p>{num(3)}GitHub 권한 화면에서 계정 이름이 내 Username인지 확인합니다.</p>'
         f'<p>{num(4)}<b class="k">Authorize streamlit</b>을 누릅니다.</p>',
         mock("github.com/login/oauth/authorize", '<div class="h">Authorize Streamlit</div><p class="muted">Streamlit by streamlit wants to access your <b>dg-lunch-0123</b> account</p>'
              + hl(3, '<span class="tag">dg-lunch-0123</span>') + '<div style="margin-top:12px">' + btn("Authorize streamlit", "green", 4) + '</div>')),
    step(f'<p>{num(5)}Streamlit으로 돌아오면 왼쪽 위에 <b class="k">내 Username</b>이 보입니다.</p>',
         mock("share.streamlit.io", hl(5, '<span class="btn">dg-lunch-0123 ▾</span>') + '<p class="muted" style="margin-top:14px">My apps</p>', "")))

account = f'''  <!-- 4 -->
  <h2 id="account">4. 계정 만들기</h2>
  <p><b>GitHub</b>는 내 코드를 보관하는 곳이고, <b>Streamlit Community Cloud</b>는 그 코드를 실행해 앱 주소를 만들어 주는 곳입니다. 새 탭에서 진행합니다.</p>
  <ol>
    <li>GitHub에 가입하고 메일 인증을 마칩니다.</li>
    <li>Streamlit에 <b>Continue with GitHub</b>로 가입합니다.</li>
    <li>Streamlit에서 <b>Connect GitHub account</b>로 두 계정을 연결합니다.</li>
  </ol>
  <p class="ok">✓ Streamlit 왼쪽 위에 내 GitHub Username이 보입니다.</p>
  <p>바로 따라 하기 어렵다면 아래 단계를 하나씩 펼쳐 화면과 비교하며 진행합니다.</p>
  <div class="guide">{gh_signup}{st_signup}{connect}</div>

'''

# ---------- 5. 첫 앱 배포 ----------
repo = stage("D", "GitHub에 저장소 만들기",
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

newfile = stage("E", "main.py 파일 만들기",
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

deploy = stage("F", "Streamlit에 배포하기",
    step(f'<p>{num(1)}Streamlit 작업 공간 오른쪽 위 <b class="k">Create app</b>을 누릅니다.</p>',
         mock("share.streamlit.io", '<div class="row"><span class="btn">dg-lunch-0123 ▾</span><span style="margin-left:auto">' + btn("Create app", "red", 1) + '</span></div>', "")),
    step(f'<p>{num(2)}이미 만든 앱이 있는지 물으면 <b class="k">Yup, I have an app</b>을 고릅니다.</p>',
         mock("share.streamlit.io/new", '<div class="h">Do you already have an app?</div>' + btn("Yup, I have an app", "", 2) + btn("Nope, create one from a template"), "")),
    step(f'<p>{num(3)}<b class="k">Repository</b>에 <code>내 Username/lunch-app</code>을 고릅니다.</p>'
         f'<p>{num(4)}<b class="k">Branch</b>는 <code>main</code>입니다.</p>'
         f'<p>{num(5)}<b class="k">Main file path</b>에 <code>main.py</code>를 적습니다.</p>'
         f'<p>{num(6)}<b class="k">Deploy</b>를 누르고 1~2분 기다립니다.</p>',
         mock("share.streamlit.io/deploy", '<div class="h">Deploy an app</div>' + field("Repository", "dg-lunch-0123/lunch-app", 3)
              + field("Branch", "main", 4) + field("Main file path", "main.py", 5) + btn("Deploy", "red", 6), "")),
    step(f'<p>{num(7)}주소가 <code>.streamlit.app</code>으로 끝나는 화면에 두 문장이 보이면 배포가 끝난 것입니다. 주소 앞부분은 사람마다 다릅니다.</p>',
         mock("lunch-app-a1b2c3.streamlit.app", '<div class="app"><h1>두근두근 급식실</h1><p>오늘 우리 학교 점심</p></div>', "")))

first_app = f'''  <!-- 5 -->
  <h2 id="first-app">5. 세 줄짜리 첫 앱 배포하기</h2>
  <div class="codewrap code"><span class="label">main.py</span><button type="button" class="copy-btn">복사</button><pre>import streamlit as st
st.title("두근두근 급식실")
st.write("오늘 우리 학교 점심")</pre></div>
  <ol>
    <li>GitHub에 <code>lunch-app</code> 저장소를 만들고, <code>main.py</code>에 위 세 줄을 넣어 저장합니다.</li>
    <li>Streamlit에서 <b>Create app</b> → Repository <code>내 Username/lunch-app</code>, Branch <code>main</code>, Main file path <code>main.py</code> → <b>Deploy</b>.</li>
  </ol>
  <p class="ok">✓ <code>.streamlit.app</code>으로 끝나는 주소에 “두근두근 급식실”과 “오늘 우리 학교 점심”이 보입니다.</p>
  <div class="guide">{repo}{newfile}{deploy}</div>

'''

submit_guide = stage("G", "앱 주소 제출하기",
    step(f'<p>{num(1)}내 앱 화면에서 브라우저 주소창을 누르고 주소 전체를 복사합니다.</p>'
         f'<p>{num(2)}구글 클래스룸 과제를 열고 댓글 칸에 붙여 넣어 게시합니다.</p>',
         mock(hl(1, '<span>https://lunch-app-a1b2c3.streamlit.app</span>'), '<div class="app"><h1>두근두근 급식실</h1><p>오늘 우리 학교 점심</p></div>', "")),
    step('<p class="mini-note">짝의 화면에 파일 목록이 보이면 GitHub 주소를 복사한 것입니다. 앱 제목이 보이는 탭의 주소를 다시 복사합니다.</p>',
         mock("classroom.google.com", '<div class="h">1차시 과제</div>' + field("수업 댓글 추가", "https://lunch-app-a1b2c3.streamlit.app", 2) + btn("게시"), "")))

submit = f'''  <!-- 6 -->
  <h2 id="submit">6. 과제 제출</h2>
  <p>브라우저 주소창의 내 앱 주소를 복사해 구글 클래스룸 과제에 댓글로 답니다.</p>
  <p class="ok">✓ 댓글에 <code>https://…streamlit.app</code> 주소가 있습니다.</p>
  <div class="guide">{submit_guide}</div>

'''

p = ROOT / "lesson01.html"
s = p.read_text(encoding="utf-8")
a = s.index("  <!-- 4 -->")
b = s.index("  <h2>🎒 오늘의 체크</h2>")
s = s[:a] + account + first_app + submit + s[b:]
p.write_text(s, encoding="utf-8")
print("1차시 단계별 안내 반영")
