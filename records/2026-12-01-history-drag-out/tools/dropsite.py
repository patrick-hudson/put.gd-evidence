"""Drop target for History drag-out acceptance (#2182): a file input and a drop zone.

Serves one page on 127.0.0.1:PORT. Every drop or file choice is POSTed back and
appended as one JSON line to LOG, so a driver can read what the browser received.
Usage: python3 dropsite.py PORT LOG
"""
import http.server, json, sys, time

PAGE = b"""<!doctype html><meta charset=utf-8><title>Drop test</title>
<style>body{font:20px sans-serif;margin:16px;background:#fafafa}
.row{display:flex;gap:16px}.box{flex:1;height:260px;border:4px dashed #888;border-radius:12px;display:flex;align-items:center;justify-content:center;flex-direction:column;background:#fff}
#zone.over{border-color:#1a7f37;background:#e9f7ee}
input[type=file]{font-size:20px;width:90%;height:200px;border:0}
pre{font:16px monospace;white-space:pre-wrap;word-break:break-all;background:#fff;border:1px solid #ccc;padding:8px;min-height:120px}</style>
<div class=row><label class=box id=pick>Upload field<input type=file id=file multiple></label>
<div class=box id=zone>Drop zone</div></div><pre id=out>waiting</pre>
<script>
const out=document.getElementById('out');
function report(kind,data){data.kind=kind;data.when=new Date().toISOString();out.textContent=JSON.stringify(data,null,1);
 fetch('/log',{method:'POST',body:JSON.stringify(data)});}
async function files(list){const r=[];for(const f of list){const b=new Uint8Array(await f.slice(0,8).arrayBuffer());r.push({name:f.name,size:f.size,type:f.type,head:Array.from(b).map(x=>x.toString(16).padStart(2,'0')).join('')});}return r;}
document.getElementById('file').addEventListener('change',async e=>report('input',{files:await files(e.target.files)}));
const zone=document.getElementById('zone');
zone.addEventListener('dragover',e=>{e.preventDefault();zone.classList.add('over');});
zone.addEventListener('dragleave',()=>zone.classList.remove('over'));
zone.addEventListener('drop',async e=>{e.preventDefault();zone.classList.remove('over');const dt=e.dataTransfer;
 const data={types:Array.from(dt.types),files:await files(dt.files)};
 for(const t of ['text/uri-list','text/plain'])data[t]=dt.getData(t);report('drop',data);});
</script>"""

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers(); self.wfile.write(PAGE)
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        with open(sys.argv[2], 'a') as log:
            log.write(json.dumps({'received': time.time(), 'data': json.loads(body)}) + '\n')
        self.send_response(204); self.end_headers()
    def log_message(self, *args):
        pass

http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1])), Handler).serve_forever()
