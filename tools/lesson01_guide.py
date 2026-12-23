"""1차시 4~7절(내 컴퓨터에서 첫 화면·GitHub 가입·제출)을 단계별 화면 예시와 함께 만들어 lesson01.html에 끼워 넣는다.
화면 예시는 실제 화면의 버튼·입력칸 이름을 그대로 옮긴 그림(HTML 글자)이다. 확대해도 선명하고 화면 읽기 프로그램이 읽는다.
사용: python3 tools/lesson01_guide.py   (dglunch 폴더에서)"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
E = lambda t: html.escape(t, quote=False)


from guide_parts import mock, win, notepad, hl, field, btn, step, num, stage  # noqa: E402

FIRST = (ROOT / "examples" / "lesson01" / "index.html").read_text(encoding="utf-8").rstrip()
APP = '<div class="app"><h1>두근두근 급식실</h1><p>{}</p></div>'

# ---------- 4. 내 컴퓨터에서 첫 화면 ----------
short = '<span class="c1">&lt;h1&gt;두근두근 급식실&lt;/h1&gt;</span>\n<span class="c2">&lt;p&gt;오늘 우리 학교 점심&lt;/p&gt;</span>'
pair = ('<div class="pair">' + notepad(short, "HTML 코드")
        + '<div class="arr"><b>브라우저가 읽으면</b><span aria-hidden="true">➜</span></div>'
        + mock("화면", '<div class="app"><h1><span class="c1">두근두근 급식실</span></h1><p><span class="c2">오늘 우리 학교 점심</span></p></div>', "") + '</div>')

save = stage("A", "메모장에 붙여 넣고 index.html로 저장하기",
    step(f'<p>{num(1)}바탕 화면에서 마우스 오른쪽 버튼 → <b class="k">새로 만들기 → 폴더</b>를 누르고, 이름을 <code>lunch-app</code>으로 적습니다.</p>'
         f'<p>{num(2)}<b class="k">시작</b>에서 <b class="k">메모장</b>을 찾아 엽니다.</p>'
         f'<p>{num(3)}위 상자의 코드를 복사해 붙여 넣습니다(<b class="k">Ctrl+V</b>).</p>',
         notepad("&lt;!DOCTYPE html&gt;\n&lt;html lang=\"ko\"&gt;\n…\n  &lt;h1&gt;두근두근 급식실&lt;/h1&gt;\n  &lt;p&gt;오늘 우리 학교 점심&lt;/p&gt;\n…", "제목 없음 - 메모장", 3)),
    step(f'<p>{num(4)}<b class="k">파일 → 다른 이름으로 저장</b>을 누르고 <code>lunch-app</code> 폴더를 엽니다.</p>'
         f'<p>{num(5)}<b class="k">파일 형식</b>을 <b class="k">모든 파일</b>로 바꿉니다.</p>'
         f'<p>{num(6)}<b class="k">파일 이름</b>에 <code>index.html</code>을 적습니다.</p>'
         f'<p>{num(7)}<b class="k">인코딩</b>이 <b class="k">UTF-8</b>인지 보고 <b class="k">저장</b>을 누릅니다.</p>',
         win("다른 이름으로 저장", '<div class="path">바탕 화면 › ' + hl(4, "lunch-app") + '</div>'
             + '<div class="sv"><label>파일 이름</label>' + hl(6, '<div class="box">index.html</div>', True)
             + '<label>파일 형식</label>' + hl(5, '<div class="box">모든 파일 (*.*) ▾</div>', True)
             + '<label>인코딩</label>' + hl(7, '<div class="box">UTF-8 ▾</div>', True) + '</div>'
             + '<div style="text-align:right;margin-top:12px">' + btn("저장", "blue") + btn("취소") + '</div>')), opened=True)

run = stage("B", "내 컴퓨터에서 열기",
    step(f'<p>{num(1)}<code>lunch-app</code> 폴더의 <code>index.html</code>을 더블 클릭합니다.</p>',
         win("📁 lunch-app", hl(1, '<div class="ico">🌐<span>index.html</span></div>'))),
    step(f'<p>{num(2)}브라우저에 내 화면이 열립니다. 주소창에는 내 컴퓨터 속 파일 위치가 보입니다. 아직 나만 볼 수 있습니다.</p>',
         mock(hl(2, "<span>파일 | C:/…/index.html</span>"), APP.format("오늘 우리 학교 점심"), "")), opened=True)

edit = stage("C", "고치고 새로고침하기",
    step(f'<p>{num(1)}메모장에서 <code>오늘 우리 학교 점심</code>을 내가 쓰고 싶은 문장으로 바꿉니다. <code>&lt;p&gt;</code>와 <code>&lt;/p&gt;</code>는 그대로 둡니다.</p>'
         f'<p>{num(2)}<b class="k">Ctrl+S</b>로 저장합니다.</p>',
         notepad('…\n  &lt;h1&gt;두근두근 급식실&lt;/h1&gt;\n  &lt;p&gt;' + hl(1, "<b>내가 좋아하는 메뉴는 떡볶이</b>") + '&lt;/p&gt;\n…')),
    step(f'<p>{num(3)}브라우저에서 <b class="k">새로고침</b>(<b class="k">F5</b>)을 누릅니다.</p>'
         '<p class="mini-note">메모장을 닫았다면 <code>index.html</code>에서 마우스 오른쪽 버튼 → <b>연결 프로그램 → 메모장</b>으로 다시 엽니다.</p>',
         mock("파일 | C:/…/index.html", APP.format("내가 좋아하는 메뉴는 떡볶이"), "", reload=3)), opened=True)

local = f'''  <!-- 4 -->
  <h2 id="local">4. 내 컴퓨터에서 첫 화면 만들기</h2>
  <p><b>HTML</b>은 웹 화면을 만드는 글입니다. <code>&lt;h1&gt;</code>은 큰 제목, <code>&lt;p&gt;</code>는 문단이라는 표시이고, 브라우저가 이 표시를 읽어 화면으로 보여 줍니다. 글이라서 메모장으로도 쓸 수 있습니다.</p>
  {pair}
  <p>아래 코드를 메모장에 붙여 넣고 <code>index.html</code>로 저장합니다.</p>
  <div class="codewrap code"><span class="label">index.html</span><button type="button" class="copy-btn">복사</button><pre>{E(FIRST)}</pre></div>
  <div class="guide">{save}{run}{edit}</div>
  <p class="ok">✓ 내가 바꾼 문장이 브라우저에 보입니다.</p>
  <details class="sample"><summary>막히면</summary>
    <ul>
      <li><b>더블 클릭했더니 메모장이 열려요.</b> 이름이 <code>index.html.txt</code>로 저장된 것입니다. A의 5번처럼 파일 형식을 <b>모든 파일</b>로 바꿔 다시 저장합니다.</li>
      <li><b>글자가 깨져요.</b> 인코딩을 <b>UTF-8</b>로 바꿔 다시 저장합니다.</li>
      <li><b>고쳤는데 그대로예요.</b> 메모장에서 <b>Ctrl+S</b>를 누른 뒤 새로고침합니다.</li>
      <li><b>크롬북이에요.</b> 메모장 대신 <b>텍스트</b> 앱을 쓰고, 파일 앱에서 <code>index.html</code>을 더블 클릭합니다.</li>
    </ul>
  </details>

'''

# ---------- 5. 계정 만들기 ----------
gh_signup = stage("D", "GitHub 가입하기",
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
         f'<p>{num(9)}맨 위에 보이는 <b class="k">내 Username</b>을 복사해 둡니다. 과제 댓글로 내고, 2차시에 앱을 공개할 때 다시 사용합니다.</p>',
         mock("github.com", '<div class="row" style="justify-content:flex-end">' + hl(8, '<span class="tag">👤</span>') + '</div>'
              '<div class="menu" style="margin-left:auto">' + hl(9, '<div><b>dg-lunch-0123</b></div>') + '<div class="muted">Your profile</div><div class="muted">Your repositories</div><div class="muted">Sign out</div></div>')),
    opened=True)

account = f'''  <!-- 5 -->
  <h2 id="account">5. GitHub 가입하기</h2>
  <p>오늘 수업의 마무리입니다. 지금 화면은 내 컴퓨터에서만 열립니다. 다른 사람도 보게 하려면 파일을 인터넷에 올려야 합니다. <b>GitHub</b>는 파일을 올려 두는 곳이고, <b>GitHub Pages</b>는 그 파일을 인터넷 주소로 열어 주는 기능입니다.</p>
  <p class="ok">✓ GitHub 오른쪽 위 프로필 메뉴에 내 Username이 보입니다.</p>
  <div class="guide">{gh_signup}</div>

'''
submit = '''  <!-- 6 -->
  <h2 id="submit">6. 제출과 숙제</h2>
  <p>내 GitHub Username을 구글 클래스룸 과제에 댓글로 답니다. 수업 안에 가입하지 못했으면 <b>다음 시간 전까지 숙제</b>로 합니다.</p>
  <p class="ok">✓ 댓글에 내 GitHub Username이 있습니다.</p>
  <p class="mini-note">2차시에 하트 투표 앱을 만들어 인터넷에 공개합니다. 그때 GitHub 계정이 필요합니다.</p>

'''

p = ROOT / "lesson01.html"
s = p.read_text(encoding="utf-8")
a = s.index("  <!-- 4 -->")
b = s.index("  <h2>🎒 오늘의 체크</h2>")
s = s[:a] + local + account + submit + s[b:]
p.write_text(s, encoding="utf-8")
print("1차시 단계별 안내 반영")
