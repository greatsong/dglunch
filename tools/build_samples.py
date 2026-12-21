"""차시별 샘플 앱(samples/)을 만든다. examples/ 의 실행 확인한 index.html을 그대로 samples/<이름>/index.html로 복사한다.
시트가 필요한 샘플은 SAMPLE_SHEET_URL(tools/sample_sheet_url.txt)이 비어 있으면 시트 대신 브라우저 안에 저장한다.
사용: python3 tools/build_samples.py   (dglunch 폴더에서)"""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples"
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

URL_FILE = ROOT / "tools" / "sample_sheet_url.txt"
SAMPLE_SHEET_URL = URL_FILE.read_text().strip() if URL_FILE.exists() else ""
SHEET_LINE = re.compile(r'const SHEET_URL = "[^"]*";[^\n]*')

# 샘플 전용: 시트 주소가 없을 때 fetch를 가로채 이 브라우저 안에 저장한다(새로고침하면 사라짐). 실제 앱에는 없다
DEMO = '''<script>
  // 샘플 전용: 구글 시트 대신 이 브라우저 안에 저장한다. 실제 앱에는 이 부분이 없다
  (function () {
    const realFetch = window.fetch, rows = [];
    window.fetch = function (url, opts) {
      if (!String(url).startsWith("demo://sheet")) return realFetch(url, opts);
      const p = new URL(String(url).replace("demo://sheet", "https://demo.invalid/")).searchParams;
      let body;
      if (p.get("menu")) {
        const code = (p.get("code") || "").trim().toUpperCase();
        if (p.has("code") && rows.some(r => r[0] === p.get("date") && r[2] === code)) body = { ok: false, error: "이 참가 코드는 오늘 이미 투표했습니다." };
        else { rows.push([p.get("date"), p.get("menu"), code]); body = { ok: true }; }
      } else {
        const counts = {};
        for (const [d, m] of rows) if (!p.get("date") || d === p.get("date")) counts[m] = (counts[m] || 0) + 1;
        body = { ok: true, counts };
      }
      return Promise.resolve(new Response(JSON.stringify(body)));
    };
  })();
</script>
<p style="font:13px system-ui;color:#777;text-align:center">샘플 화면입니다. 실제 앱은 구글 시트에 저장하지만, 이 샘플은 브라우저 안에만 저장합니다.</p>
'''

SAMPLES = [
    ("01", "1차시 · 첫 앱", "examples/lesson01/index.html", False),
    ("02", "2·3차시 · 오늘 메뉴 하트 투표", "examples/lesson03/step2_menu.html", False),
    ("03a", "3차시 · 날짜별 급식", "examples/lesson03/step3_date.html", False),
    ("03b", "3차시 · 자주 나온 메뉴", "examples/lesson03/step4_often.html", False),
    ("04", "4차시 · 하트 시트에 저장", "examples/lesson04/index.html", True),
    ("05", "5차시 · 한 파일 두 화면", "examples/lesson05/index.html", False),
    ("06a", "6차시 · 반찬 밸런스 게임(식단 팀)", "examples/team/balance.html", True),
    ("06b", "6차시 · 배식 안내(배식 팀)", "examples/team/portion.html", True),
    ("06c", "6차시 · 날짜별 메뉴(자유 팀)", "examples/team/menu_by_date.html", False),
]

for slug, title, src, sheet in SAMPLES:
    page = (ROOT / src).read_text(encoding="utf-8")
    if sheet:
        if SAMPLE_SHEET_URL:
            page = SHEET_LINE.sub(f'const SHEET_URL = "{SAMPLE_SHEET_URL}";  // 샘플: 실제 앱에서는 내 웹 앱 URL', page, count=1)
        else:
            page = SHEET_LINE.sub('const SHEET_URL = "demo://sheet";  // 샘플: 실제 앱에서는 내 웹 앱 URL', page, count=1)
            page = page.replace("<body>", "<body>\n" + DEMO, 1)
    (OUT / slug).mkdir()
    (OUT / slug / "index.html").write_text(page, encoding="utf-8")

links = "\n".join(f'    <li><a href="{s}/">{html.escape(t)}</a></li>' for s, t, _, _ in SAMPLES)
(OUT / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>두근두근 급식실 · 차시별 샘플 앱</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 600px; margin: 32px auto; padding: 0 16px; }}
    li {{ margin: 10px 0; font-size: 18px; }}
  </style>
</head>
<body>
  <h1>🍱 두근두근 급식실 · 차시별 샘플 앱</h1>
  <p>교재의 기준 코드(<code>index.html</code> 한 파일)를 그대로 공개한 예시입니다.</p>
  <ul>
{links}
  </ul>
  <p><a href="../">← 교재 목차</a></p>
</body>
</html>
''', encoding="utf-8")
print("샘플", len(SAMPLES), "개 · 시트 주소", "있음" if SAMPLE_SHEET_URL else "없음(브라우저 안 저장)")
