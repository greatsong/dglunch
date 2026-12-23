"""화면 예시 그림의 부품. lesson01_guide.py 와 build_pages.py 가 함께 쓴다.
그림은 실제 화면의 버튼, 입력칸 이름을 그대로 옮긴 HTML이다(GitHub 화면은 2026-12-23에 대조). 확대해도 선명하고 화면 읽기 프로그램이 읽는다."""
import re


def mock(url, inner, cls="gh", reload=None):
    """reload: 새로고침 버튼에 붙일 번호"""
    label = re.sub(r"<[^>]+>", "", url)
    re_btn = hl(reload, "⟳") if reload else ""
    return (f'<figure class="mock {cls}" aria-label="{label} 화면 예시"><div class="bar"><i></i><i></i><i></i>{re_btn}'
            f'<span class="url">{url}</span></div><div class="screen">{inner}</div></figure>')


def win(title, inner, cls=""):
    """윈도우 창(메모장, 폴더, 저장 창)"""
    label = re.sub(r"<[^>]+>", "", title)
    return (f'<figure class="mock win {cls}" aria-label="{label} 화면 예시"><div class="bar"><span class="ttl">{title}</span>'
            f'<span class="ctl">─ □ ✕</span></div><div class="screen">{inner}</div></figure>')


def notepad(body, title="index.html - 메모장", n=None):
    ed = f'<div class="editor">{body}</div>'
    return win("📝 " + title, '<div class="menubar">파일　편집　보기</div>' + (hl(n, ed, True) if n else ed), "note")


def hl(n, html, block=False):
    return f'<span class="hl" data-n="{n}" style="display:{"block" if block else "inline-block"}">{html}</span>'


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


def stage(n, title, *steps, opened=False, id=""):
    return (f'<details{f" id={chr(34)}{id}{chr(34)}" if id else ""}{" open" if opened else ""}><summary><span class="n">{n}</span>{title}</summary>'
            f'<div class="gbody">{"".join(steps)}</div></details>')


def flow(*cards):
    """(그림, 제목, 설명) 카드를 화살표로 잇는다. 카드 사이 글은 ('→', 글) 로 넣는다"""
    out = []
    for c in cards:
        if c[0] == "→":
            out.append(f'<div class="arr"><b>{c[1]}</b><span aria-hidden="true">➜</span></div>')
        else:
            out.append(f'<div class="fc {c[3] if len(c) > 3 else ""}"><div class="pic" aria-hidden="true">{c[0]}</div><div class="t">{c[1]}</div><p>{c[2]}</p></div>')
    return f'<div class="flow">{"".join(out)}</div>'


CYCLE = flow(
    ("📝", "메모장", "코드를 붙여 넣고 저장"),
    ("→", "F5"),
    ("🖥️", "내 브라우저", "새로고침해 확인, 고칠 곳은 다시 메모장에서"),
    ("→", "마음에 들면"),
    ("🌐", "GitHub", "파일을 올려 모두에게 공개", "go"))

DROP = ('<div class="drop"><div style="font-size:30px">📄</div><b>Drag files here to add them to your repository</b>'
        '<div>Or <span class="lnk">choose your files</span></div></div>')


def upload_steps(files="index.html", repo="lunch-app", start=1):
    """이미 있는 저장소에 파일을 올려 덮어쓰기"""
    a = start
    return (step(f'<p>{num(a)}GitHub에서 <code>{repo}</code> 저장소를 열고 <b class="k">Add file</b>(창이 좁으면 <b class="k">+</b>) → <b class="k">Upload files</b>를 누릅니다.</p>',
                 mock(f"github.com/dg-lunch-0123/{repo}", f'<div class="row"><b>{repo}</b><span class="tag">Public</span><span style="margin-left:auto">' + btn("Add file ▾", "", a)
                      + '</span><span class="btn green">Code ▾</span></div><div class="menu" style="margin:10px 0 0 auto;max-width:190px"><div class="muted">Create new file</div><div><b>⬆ Upload files</b></div></div>'
                      '<div class="file" style="margin-top:10px">📄 index.html</div>'))
            + step(f'<p>{num(a+1)}내 컴퓨터의 바꾼 파일을 상자 안으로 끌어 놓습니다. 같은 이름이면 새 파일로 바뀝니다.</p>'
                   f'<p>{num(a+2)}초록색 <b class="k">Commit changes</b>를 누릅니다.</p>'
                   f'<p>{num(a+3)}1~2분 뒤 내 앱 주소를 새로고침합니다.</p>',
                   mock(f"github.com/dg-lunch-0123/{repo}/upload/main", hl(a+1, DROP, True) + '<div style="margin-top:16px">' + btn("Commit changes", "green", a+2) + '</div>')))

# ---------- 처음 공개하기 (2차시) ----------
HEART = ('<div class="app"><h1>두근두근 급식실</h1><p>오늘의 메뉴에 하트를 눌러 주세요.</p></div>'
         '<div style="margin-top:8px"><span class="btn">비빔밥 ❤️ 3</span><span class="btn">미역국 ❤️ 1</span></div>')
overview = flow(
    ("📁", "내 컴퓨터", "<code>index.html</code><br>나만 볼 수 있어요"),
    ("→", "올리기"),
    ("🗄️", "GitHub 저장소", "<code>lunch-app</code><br>파일을 보관해요"),
    ("→", "Pages 켜기"),
    ("🌐", "인터넷 주소", "<code>…github.io/lunch-app/</code><br>누구나 볼 수 있어요", "go"))

repo = stage("B", "저장소 만들기",
    step(f'<p>{num(1)}<a href="https://github.com/new" target="_blank" rel="noopener">github.com/new ↗</a>를 엽니다. <b class="k">Repository name</b>에 <code>lunch-app</code>을 적습니다.</p>'
         f'<p>{num(2)}<b class="k">Public</b>인지 봅니다. 나머지는 그대로 둡니다.</p>'
         f'<p>{num(3)}맨 아래 <b class="k">Create repository</b>를 누릅니다.</p>',
         mock("github.com/new", '<div class="h">Create a new repository</div>'
              '<div class="row" style="align-items:flex-end"><div class="f" style="margin:0"><label>Owner</label><div class="box">dg-lunch-0123 ▾</div></div>'
              '<span style="font-size:22px">/</span>' + hl(1, '<div class="f" style="margin:0"><label>Repository name</label><div class="box">lunch-app</div></div>') + '</div>'
              '<div class="set"><b>Choose visibility</b>' + btn("Public ▾", "", 2) + '</div>'
              '<div style="text-align:right">' + btn("Create repository", "green", 3) + '</div>')), opened=True, id="d1")

up = stage("C", "index.html 올리기",
    step(f'<p>{num(1)}새 저장소 화면에서 <b class="k">uploading an existing file</b>을 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app", '<div class="h">Quick setup</div>'
              '<p class="muted" style="font-size:14px">Get started by creating a new file or ' + hl(1, '<span class="lnk">uploading an existing file</span>') + '.</p>')),
    step(f'<p>{num(2)}<code>lunch-app</code> 폴더의 <code>index.html</code>을 상자 안으로 끌어 놓습니다.</p>'
         f'<p>{num(3)}상자 아래에 <code>index.html</code>이 나타나면 초록색 <b class="k">Commit changes</b>를 누릅니다. 커밋은 ‘저장소에 저장하기’라는 뜻입니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/upload", hl(2, DROP, True)
              + '<div class="file" style="margin:12px 0">📄 index.html</div>' + btn("Commit changes", "green", 3))), opened=True, id="d2")

pages_on = stage("D", "GitHub Pages 켜기",
    step(f'<p>{num(1)}저장소 위쪽의 <b class="k">Settings</b>를 누릅니다. 안 보이면 <b class="k">More</b> 안에 있습니다.</p>'
         f'<p>{num(2)}왼쪽 목록에서 <b class="k">Pages</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/settings", '<div class="row"><span class="muted">Code</span><span class="muted">Issues</span><span class="muted">Pull requests</span>' + btn("⚙ Settings", "", 1) + '</div>'
              '<div class="menu" style="margin-top:14px"><div class="muted">General</div><div class="muted">Collaborators</div><div class="muted">⋮</div>' + hl(2, '<div><b>Pages</b></div>') + '</div>')),
    step(f'<p>{num(3)}<b class="k">Branch</b>의 <b class="k">None</b>을 눌러 <code>main</code>으로 바꿉니다. 옆 칸은 <code>/ (root)</code> 그대로 둡니다.</p>'
         f'<p>{num(4)}<b class="k">Save</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/settings/pages", '<div class="h">GitHub Pages</div>' + field("Source", "Deploy from a branch ▾")
              + '<div class="f" style="margin:0"><label>Branch</label></div><div class="row" style="gap:18px">' + btn("main ▾", "", 3) + '<span class="btn">/ (root) ▾</span>' + btn("Save", "", 4) + '</div>')), opened=True, id="d3")

visit = stage("E", "내 앱 주소 열기",
    step(f'<p>{num(1)}1~2분 기다렸다가 Pages 화면을 새로고침합니다. <b class="k">Your site is live at</b>이 나오면 <b class="k">Visit site</b>를 누릅니다.</p>',
         mock("github.com/dg-lunch-0123/lunch-app/settings/pages", '<div class="live"><b>Your site is live at</b> <span class="lnk">https://dg-lunch-0123.github.io/lunch-app/</span><br>' + btn("↗ Visit site", "", 1) + '</div>')),
    step(f'<p>{num(2)}이제 휴대폰으로도, 친구도 이 주소로 볼 수 있습니다.</p>'
         '<p class="mini-note">404가 나오면 1~2분 더 기다립니다. 그래도 같으면 저장소 첫 화면의 파일 이름이 정확히 <code>index.html</code>인지 봅니다.</p>',
         mock(hl(2, "<span>dg-lunch-0123.github.io/lunch-app/</span>"), HEART, "")), opened=True, id="d4")

DEPLOY = f'''{overview}
<nav class="jump" aria-label="공개 단계"><a href="#d1">B 저장소 만들기</a><a href="#d2">C 파일 올리기</a><a href="#d3">D Pages 켜기</a><a href="#d4">E 주소 열기</a></nav>
<div class="guide">{repo}{up}{pages_on}{visit}</div>'''
