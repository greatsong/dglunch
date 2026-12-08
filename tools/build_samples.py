"""차시별 샘플 앱(samples/)을 만든다. examples/ 의 실행 확인한 코드를 stlite(브라우저 안 파이썬)로 띄운다.
시트가 필요한 샘플은 SAMPLE_SHEET_URL 이 비어 있으면 저장 없이 화면만 보여 준다.
사용: python3 tools/build_samples.py   (dglunch 폴더에서)"""
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples"
OUT.mkdir(exist_ok=True)
(OUT / "pages").mkdir(exist_ok=True)
for old in (OUT / "pages").glob("*.py"):
    old.unlink()

# 시연용 시트 주소(Code_v2.gs 배포본). 비어 있으면 시트 없이 화면만 보여 준다
SAMPLE_SHEET_URL = (ROOT / "tools" / "sample_sheet_url.txt").read_text().strip() if (ROOT / "tools" / "sample_sheet_url.txt").exists() else ""

import re
SHEET_LINE = re.compile(r'^SHEET_URL = "[^"]*/exec".*$', re.M)
SHEET_SHIM = (
    f'SHEET_URL = "{SAMPLE_SHEET_URL}"  # 샘플: 실제 앱에서는 내 웹 앱 URL\n'
    'if not SHEET_URL:\n'
    '    # 샘플 전용: 시트 대신 이 브라우저 안에 저장한다(새로고침하면 사라짐). 실제 앱에는 이 부분이 없다\n'
    '    st.caption("샘플 화면입니다. 실제 앱은 구글 시트에 저장하지만, 이 샘플은 브라우저 안에만 저장합니다.")\n'
    '    SHEET_URL = "demo://sheet"\n'
    '    _real_get = requests.get\n'
    '    class _Res:\n'
    '        def __init__(self, data): self._d = data\n'
    '        def json(self): return self._d\n'
    '    def _fake_get(url, params=None, **kw):\n'
    '        if url != "demo://sheet":\n'
    '            return _real_get(url, params=params, **kw)\n'
    '        rows = st.session_state.setdefault("_demo_rows", [])\n'
    '        p = params or {}\n'
    '        if p.get("menu"):\n'
    '            code = str(p.get("code", "")).strip().upper()\n'
    '            if "code" in p and any(r[0] == p.get("date") and r[2] == code for r in rows):\n'
    '                return _Res({"ok": False, "error": "이 참가 코드는 오늘 이미 투표했습니다."})\n'
    '            rows.append((p.get("date"), p["menu"], code))\n'
    '            return _Res({"ok": True})\n'
    '        counts = {}\n'
    '        for d, m, c in rows:\n'
    '            if not p.get("date") or d == p["date"]:\n'
    '                counts[m] = counts.get(m, 0) + 1\n'
    '        return _Res({"ok": True, "counts": counts})\n'
    '    requests.get = _fake_get\n'
)

def sheet_sample(src, demo_body):
    code = (ROOT / src).read_text(encoding="utf-8")
    code = SHEET_LINE.sub(lambda m: SHEET_SHIM.rstrip("\n"), code, count=1)
    return code + demo_body


PAGES = [
    ("1_1차시_첫_앱.py", (ROOT / "examples/lesson01/main.py").read_text(encoding="utf-8")),
    ("2_2차시_하트_투표.py", (ROOT / "examples/lesson02/app_image.py").read_text(encoding="utf-8")),
    ("3_3차시_날짜별_급식.py", (ROOT / "examples/lesson03/step3_date.py").read_text(encoding="utf-8")),
    ("4_3차시_자주_나온_메뉴.py", (ROOT / "examples/lesson03/step4_often.py").read_text(encoding="utf-8")),
    ("5_4차시_하트_저장.py", sheet_sample("examples/lesson04/main.py", "")),
    ("6_6차시_반찬_월드컵.py", sheet_sample("examples/team/worldcup.py", "")),
    ("7_6차시_배식_안내.py", sheet_sample("examples/team/portion.py", "")),
    ("8_6차시_날짜별_메뉴.py", (ROOT / "examples/team/menu_by_date.py").read_text(encoding="utf-8")),
]

MAIN = '''import streamlit as st

st.title("🍱 두근두근 급식실 · 차시별 샘플 앱")
st.write("왼쪽 메뉴에서 차시를 고르면 그 차시에 만드는 앱의 완성 예시가 열립니다.")
st.write("교재의 기준 코드를 그대로 브라우저 안에서 실행합니다. 처음 열 때 30초쯤 걸립니다.")
'''

for name, body in PAGES:
    (OUT / "pages" / name).write_text(body, encoding="utf-8")
(OUT / "main.py").write_text(MAIN, encoding="utf-8")

files = ['          "main.py": { url: "./main.py" },']
for name, _ in PAGES:
    files.append(f'          "pages/{name}": {{ url: "./pages/{urllib.parse.quote(name)}" }},')

INDEX = f'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>두근두근 급식실 · 차시별 샘플 앱</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🍱</text></svg>" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@1.4.0/build/stlite.css" />
  <style>
    #loading {{ font-family: -apple-system, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif; padding: 56px 24px; text-align: center; color: #3a2e1a; }}
    #loading h2 {{ margin: 0 0 10px; font-size: 22px; }}
    #loading p {{ margin: 4px 0; color: #6b5d45; font-size: 15px; }}
  </style>
</head>
<body>
  <div id="root">
    <div id="loading">
      <h2>🍱 두근두근 급식실 · 차시별 샘플 앱</h2>
      <p>브라우저 안에서 파이썬을 준비하고 있습니다.</p>
      <p>처음 열 때 30초에서 1분쯤 걸립니다.</p>
    </div>
  </div>
  <script type="module">
    import {{ mount }} from "https://cdn.jsdelivr.net/npm/@stlite/browser@1.4.0/build/stlite.js";
    mount(
      {{
        requirements: ["requests", "pandas", "tzdata"],
        entrypoint: "main.py",
        streamlitConfig: {{ "theme.base": "light" }},
        files: {{
{chr(10).join(files)}
        }},
      }},
      document.getElementById("root")
    );
  </script>
</body>
</html>
'''
(OUT / "index.html").write_text(INDEX, encoding="utf-8")
print("샘플", len(PAGES), "쪽 · 시트 주소", "있음" if SAMPLE_SHEET_URL else "없음")
