import json,sys,secrets,subprocess,socket,ipaddress
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import re
base=json.loads(Path('catalog.json').read_text())
known=dict(base)
items={}
errors=0
def public(url):
    p=urlsplit(url)
    if p.scheme!='https' or not p.hostname or p.username or p.port not in (443,None) or not re.fullmatch('[a-zA-Z0-9.-]+',p.hostname): raise ValueError()
    return p.hostname
class OPML(HTMLParser):
    def handle_starttag(self,tag,attrs):
        global errors
        if tag!='outline':return
        a=dict(attrs)
        url=a.get('xmlurl') or ''
        name=(a.get('title') or a.get('text') or '')[:100].strip()
        match=re.match(r'https://(?:www\.)?xiaoyuzhoufm\.com/podcast/([0-9a-f]{24})(?:[/?#]|$)',a.get('htmlurl') or url)
        if not url and not match:return
        pid=match[1] if match else known.get(name)
        if not pid:
            try: public(url)
            except ValueError:
                errors+=1
                return
        items.setdefault(pid or url,[name or '未命名频道',pid])
for f in sorted(Path('Import').glob('*')):
    if f.name.startswith('.') or f.suffix.lower()!='.opml':continue
    try:
        if f.stat().st_size>4194304:raise ValueError()
        data=f.read_text(encoding='utf-8-sig')
        if '</opml>' not in data.lower():raise ValueError()
        parser=OPML()
        parser.feed(data)
        parser.close()
    except Exception:errors+=1
n=len(items)
for name,pid in base:items.setdefault(pid,[name,pid])
print('import',n,'total',len(items),'errors',errors,flush=True)
def encode(v):return json.dumps(v).replace('<','\\u003c')
src=Path('base.js').read_text()
src=src[:src.index('const shows')]+'const shows = '+encode([v for v in items.values() if v[1]])+';\n    '+src[src.index('const locationId'):]
if not Path('controls.js').exists() or Path('controls.js').read_text()!=src:
    Path('controls.new').write_text(src)
    Path('controls.new').replace('controls.js')
page=Path('home.html').read_text().replace('__DATA__',encode([list(items.values()),n,errors])).encode()
token='/'+secrets.token_hex(16)+'/'
def fetch(url):
    host=public(url)
    ip=socket.gethostbyname(host)
    if not ipaddress.ip_address(ip).is_global:raise ValueError()
    p=subprocess.Popen(['curl','-q','--cacert','/mnt/SDCARD/Apps/XYPSmart/mpv/ca-certificates.crt','-A','XYZPod/1.0 (RSS Reader)','-fsS','--max-time','14','--noproxy','*','--proto','=https','--resolve',host+':443:'+ip,'--',url],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try:
        data=p.stdout.read(6000001)
        if len(data)>6000000 or p.wait()!=0:raise ValueError()
        return data
    finally:
        if p.poll() is None:p.kill();p.wait()
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def do_GET(self):
        if self.path==token:data,mime=page,'text/html'
        elif self.path.startswith(token+'feed/') and self.path.split('/')[-1].isdigit():
            try:data,mime=fetch(list(items)[int(self.path.split('/')[-1])]),'text/plain'
            except Exception:return self.send_error(502)
        else:return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Path(sys.argv[1]).write_text('http://127.0.0.1:'+str(server.server_port)+token+'\n')
server.serve_forever()
