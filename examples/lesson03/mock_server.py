# Apps Script 웹 앱과 같은 규칙으로 답하는 로컬 모의 서버
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
CODES = {"BKQT", "WSLD"}; ROWS = []
class H(BaseHTTPRequestHandler):
    def _send(self, o):
        b = json.dumps(o, ensure_ascii=False).encode(); self.send_response(200)
        self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        day = parse_qs(urlparse(self.path).query).get("date", [""])[0]; c = {}
        for d, m, k in ROWS:
            if not day or d == day: c[m] = c.get(m, 0) + 1
        self._send({"ok": True, "counts": c})
    def do_POST(self):
        b = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        code = str(b.get("code", "")).strip().upper()
        if code not in CODES: return self._send({"ok": False, "error": "없는 참가 코드입니다."})
        if any(d == b["date"] and k == code for d, m, k in ROWS): return self._send({"ok": False, "error": "이 참가 코드는 오늘 이미 투표했습니다."})
        ROWS.append((b["date"], b["menu"], code)); self._send({"ok": True})
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 4199), H).serve_forever()
