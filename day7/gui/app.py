from search import retrieve, tokenize, to_concepts
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs,urlsplit
from pathlib import Path
from html import escape as esc
import csv,webbrowser,threading,sys
root=Path(__file__).parent
with (root/'domains.csv').open(encoding='utf-8') as f:
    domains={r['code']:r for r in csv.DictReader(f)}
template=(root/'index.html').read_text(encoding='utf-8')

def search(key,q,extra,alpha):
    d=domains[key]
    docs=[dict(id=f'{key}-{i}',text=d[t]) for i,t in enumerate(['title','other','third'],1)]
    glossary={'topic':[d['phrase'],d['canonical']]+[x.strip() for x in extra.split(',') if x.strip()]}
    return retrieve(q,docs,glossary,alpha,min_score=0),glossary

def render(p):
    key=p.get('d','BNK')
    d=domains[key]
    q=p.get('q',d['example']).strip()
    extra=p.get('extra','')
    alpha=float(p.get('a','.5'))
    cutoff=float(p.get('c','.08'))
    k=int(p.get('k','3'))
    if not (0<=cutoff<=1 and 1<=k<=3 and len(q)<=200 and len(extra)<=200):raise ValueError
    rows,g=search(key,q,extra,alpha)
    opts=''.join(f'<option value="{code}" {"selected" if code==key else ""}>{item["domain"]}</option>' for code,item in domains.items())
    cards=''
    for field,label in [('keyword','Keyword'),('meaning','Glossary'),('score','Hybrid')]:
        hits=sorted([r for r in rows if r[field]>0 and r[field]>=cutoff],key=lambda r:(-r[field],r['id']))[:k]
        body=''.join(f'<div class="hit"><b>{r["id"]}</b><strong>{r[field]:.4f}</strong><p>{esc(r["text"])}</p><meter min="0" max="1" value="{r[field]}"></meter></div>' for r in hits)
        cards+=f'<article><h3>{label}</h3>{body or "<p>No match above the cutoff.</p>"}</article>'
    table=''.join(f'<tr><td>{r["id"]} · {esc(r["text"])}</td><td>{r["keyword"]:.5f}</td><td>{r["meaning"]:.5f}</td><td>{r["score"]:.5f}</td></tr>' for r in rows)
    best=rows[0]
    formula=f'{alpha:g} × {best["keyword"]:.5f} + {1-alpha:g} × {best["meaning"]:.5f} ≈ {best["score"]:.5f}'
    examples=''.join(f'<button type="button" onclick="this.form.q.value=this.textContent;this.form.requestSubmit()">{esc(x)}</button>' for x in [d['example'],d['other'],'Lunar eclipse'])
    return template%dict(options=opts,query=esc(q),extra=esc(extra),alpha=alpha,cutoff=cutoff,k=k,cards=cards,table=table,formula=formula,
        phrase=esc(' ↔ '.join(g['topic'])),examples=examples,tokens=esc(' · '.join(tokenize(q)) or '—'),normalized=esc(to_concepts(q,g) or '—'))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlsplit(self.path)
        if u.path!='/':return self.send_error(404)
        try: body=render({k:v[0] for k,v in parse_qs(u.query,keep_blank_values=True).items()}).encode()
        except (KeyError,ValueError):return self.send_error(400,'Check inputs and reload')
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body)
    def log_message(self,*args):pass

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    url='http://127.0.0.1:'+str(server.server_port)
    print('Open',url,' | Ctrl+C to stop',flush=True)
    if '--quiet' not in sys.argv:threading.Timer(.5,webbrowser.open,args=[url]).start()
    try:server.serve_forever()
    except KeyboardInterrupt:server.server_close()
