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
            + step(f'<p>{num(a+1)}내 컴퓨터의 <code>{files}</code>을 상자 안으로 끌어 놓습니다. 같은 이름이면 새 파일로 바뀝니다.</p>'
                   f'<p>{num(a+2)}초록색 <b class="k">Commit changes</b>를 누릅니다.</p>'
                   f'<p>{num(a+3)}1~2분 뒤 내 앱 주소를 새로고침합니다.</p>',
                   mock(f"github.com/dg-lunch-0123/{repo}/upload/main", hl(a+1, DROP, True) + '<div style="margin-top:16px">' + btn("Commit changes", "green", a+2) + '</div>')))
