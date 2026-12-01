"""Tiny link receiver for #2182 lab rows: POST /upload (multipart field "file") stores the
file and answers {"url": "http://127.0.0.1:PORT/f/<id>/<name>"}; GET serves it back.
Usage: python3 rx.py PORT DIR"""
import email.parser, email.policy, http.server, json, os, sys, uuid
from urllib.parse import quote, unquote

PORT, DIR = int(sys.argv[1]), sys.argv[2]
os.makedirs(DIR, mode=0o700, exist_ok=True)
CRLF = b'\r\n'


class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        raw = self.rfile.read(int(self.headers['Content-Length']))
        head = b'Content-Type: ' + self.headers['Content-Type'].encode() + CRLF + CRLF
        message = email.parser.BytesParser(policy=email.policy.default).parsebytes(head + raw)
        part = next(p for p in message.iter_parts() if p.get_param('name', header='content-disposition') == 'file')
        ident = uuid.uuid4().hex[:12]
        name = os.path.basename(part.get_filename() or 'upload.bin')
        os.makedirs(os.path.join(DIR, ident))
        with open(os.path.join(DIR, ident, name), 'wb') as out:
            out.write(part.get_payload(decode=True))
        body = json.dumps({'url': 'http://127.0.0.1:%d/f/%s/%s' % (PORT, ident, quote(name))}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parts = unquote(self.path).split('/')
        ok = len(parts) == 4 and parts[1] == 'f' and '..' not in parts
        path = os.path.join(DIR, parts[2], parts[3]) if ok else ''
        if not path or not os.path.isfile(path):
            self.send_response(404)
            self.end_headers()
            return
        with open(path, 'rb') as f:
            data = f.read()
        self.send_response(200)
        self.send_header('Content-Type', 'image/png' if path.endswith('.png') else 'application/octet-stream')
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
