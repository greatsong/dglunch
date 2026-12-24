"""4차시 프롬프트 네 개. 한 대화에서 ① → ② → ③ → ④ 차례로 보낸다(함수 만들기 → 앱에 연결 → 새로고침 → 순위).
교재와 시험기가 이 파일을 함께 읽는다. 문장을 고치면 다시 여러 AI로 시험한다."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOLDER = "https://script.google.com/macros/s/내_웹앱_ID/exec"

CALL = f'''구글 시트와 주고받는 callSheet 함수를 만들고, 잘 되는지 눌러 볼 수 있는 시험 페이지를 만들어 줘.

const SHEET_URL = "{HOLDER}";

- 저장: callSheet({{ date: "20261224", menu: "비빔밥" }}) → 시트의 답은 {{"ok": true}}
- 읽기: callSheet({{ date: "20261224" }}) → 시트의 답은 {{"ok": true, "counts": {{"비빔밥": 1}}}}
- 괄호 안의 값을 SHEET_URL 뒤에 붙여 GET으로 부르면 돼. 헤더는 넣지 마.
- 시트의 답이 {{"ok": false, "error": "까닭"}}이거나 연결하지 못하면, 까닭을 빨간 글씨로 보여 줘.
- 시험 페이지에는 날짜와 메뉴 칸, [저장하기]와 [읽어 오기] 버튼을 두고, 시트의 답을 그대로 보여 줘.
- HTML 파일 하나로, 외부 라이브러리 없이 전체 코드를 한 번에 줘.'''

APP = '''좋아, 시험이 잘 됐어! 이제 아래 index.html을 고쳐서, 하트가 구글 시트에 저장되게 해 줘.
- 방금 만든 callSheet 함수를 그대로 넣어서 써 줘.
- 앱을 열면 시트에서 하트 수를 읽어 와 버튼에 보여 줘.
- 하트를 누르면 숫자를 바로 1 올리고 시트에 저장해 줘. 저장이 끝날 때까지 하트 버튼은 잠가 줘.
- 저장하지 못하면 숫자를 되돌리고 까닭을 보여 줘.
- index.html 파일 하나로, 외부 라이브러리 없이 전체 코드를 한 번에 줘.

──── 지금 내 index.html ────
''' + (ROOT / "examples/lesson03/step2_menu.html").read_text(encoding="utf-8").rstrip()

REFRESH = '''좋아! 제목 아래에 [새로고침] 버튼을 붙여 줘.
- 누르면 시트에서 하트 수만 다시 읽어 와서 보여 주고, 언제 읽었는지 시각도 보여 줘.
- 이번에도 index.html 전체 코드를 한 번에 줘.'''

RANK = '''좋아! 하트 버튼 아래에 오늘의 하트 순위를 가로 막대그래프로 보여 줘.
- 이번에도 index.html 전체 코드를 한 번에 줘.'''

CHAIN = [("call", CALL), ("app", APP), ("refresh", REFRESH), ("rank", RANK)]
