# Code_v1/v2.gs 와 같은 규칙으로 답하는 로컬 모의 서버. 사용: python3 mock_server.py [v1|v2]
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
V2 = len(sys.argv) > 1 and sys.argv[1] == "v2"
CODES = {"BKQT", "WSLD"}; ROWS = []
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        p = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        if p.get("menu"):
            code = p.get("code", "").strip().upper()
            if V2 and code not in CODES: out = {"ok": False, "error": "없는 참가 코드입니다."}
            elif V2 and any(d == p.get("date") and k == code for d, m, k in ROWS): out = {"ok": False, "error": "이 참가 코드는 오늘 이미 투표했습니다."}
            else: ROWS.append((p.get("date"), p["menu"], code)); out = {"ok": True}
        else:
            c = {}
            for d, m, k in ROWS:
                if not p.get("date") or d == p["date"]: c[m] = c.get(m, 0) + 1
            out = {"ok": True, "counts": c}
        b = json.dumps(out, ensure_ascii=False).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 4199), H).serve_forever()
