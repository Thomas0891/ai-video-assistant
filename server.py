"""Stdlib-only local server: python3 server.py -> http://localhost:8000"""
import json, pathlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import core
ROOT = pathlib.Path(__file__).parent
class H(BaseHTTPRequestHandler):
    def send_json(self, data, code=200):
        body=json.dumps(data).encode(); self.send_response(code)
        self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        try:
            if u.path in ("/","/index.html"):
                body=(ROOT/"dashboard.html").read_bytes(); self.send_response(200)
                self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(body)
            elif u.path=="/api/evaluate": self.send_json(core.evaluate(float(q.get("threshold",["0.55"])[0])))
            elif u.path=="/api/research": self.send_json(core.run_research(q.get("topic",["AI"])[0]))
            elif u.path=="/api/health": self.send_json({"status":"ok"})
            else: self.send_json({"error":"not found"},404)
        except Exception as e: self.send_json({"error":str(e)},400)
    def do_POST(self):
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            if self.path=="/api/score": self.send_json(core.score_answer(data.get("answer",""), data.get("keywords",[])))
            elif self.path=="/api/analyse":
                r=core.analyse(data.get("transcript","")); r["qa"]=core.answer_question(data.get("question",""), r["chunks"]); self.send_json(r)
            else: self.send_json({"error":"not found"},404)
        except Exception as e: self.send_json({"error":str(e)},400)
    def log_message(self,*a): pass
if __name__=="__main__":
    print("Open http://localhost:8000"); HTTPServer(("127.0.0.1",8000),H).serve_forever()
