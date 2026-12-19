from core import *
from html import escape
from urllib.parse import urlsplit,parse_qs
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
cases={p.stem:json.loads(p.read_text()) for p in sorted(Path(__file__).with_name('domains').glob('*.json'))}

def page(params):
    key=params.get('domain','hr')
    case=json.loads(json.dumps(cases[key]))
    topic,syn=case['concepts']['topic']
    opts=''.join(f'<option value="{k}" {"selected" if k==key else ""}>{v["name"]}</option>' for k,v in cases.items())
    query=params.get('q','').strip() or syn
    extra=params.get('extra','')
    case['concepts']['topic'] += [s.strip() for s in extra.split(',') if s.strip()]
    alpha=float(params.get('alpha','.5'))
    value=params.get('value','')
    result=answer(case,query,int(value) if value else None,alpha)
    view=lambda obj:escape(json.dumps(obj,indent=2,ensure_ascii=False))
    report=''
    for a in (1,alpha):
        checks=evaluate(case,case['concepts'],a)
        report+=f'<h3>α = {a} · {sum(x["passed"] for x in checks)}/5 sample checks</h3>'
        report+='<table><tr><th>Question<th>Expected<th>Retrieved</tr>'+''.join(f'<tr><td>{escape(x["query"])}<td>{x["expected"]}<td>{x["actual"]}</tr>' for x in checks)+'</table>'
    return f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
    <title>Capstone lab</title><style>body{{max-width:920px;margin:4% auto;padding:0 18px;font:17px/1.5 system-ui;color:#12334b;background:#f4f8fa}}
    section,details{{background:white;padding:22px;border-radius:14px;margin:16px 0}}label{{display:block;margin:10px 0}}input,select,button{{padding:10px;font:inherit;border:1px solid #89aaaa;border-radius:6px;max-width:95%}}button{{background:#006958;color:white;cursor:pointer}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#ecf6f4;padding:15px}}td,th{{text-align:left;padding:6px;border-bottom:1px solid #ddd}}table{{width:100%}}summary{{cursor:pointer}}</style>
    <b>EDUHUBSPOT &nbsp; / &nbsp; INDIVIDUAL CAPSTONE</b><h1>{case['name']}</h1>
    <form><select name=domain>{opts}</select> <button>Load project and reset</button></form>
    <section><b>1 · Find the evidence</b><p>Try “{syn}” and “{topic}”. Then try an unrelated question. Use fictional inputs only.</p>
    <form><input type=hidden name=domain value="{key}">
    <label>Question<br><input size=58 name=q value="{escape(query)}"></label>
    <label>Extra phrases for “{topic}”, separated by commas<br><input size=58 name=extra value="{escape(extra)}"></label>
    <label>Keyword weight (0 to 1) <input type=number name=alpha step=.05 min=0 max=1 required value="{alpha}"></label>
    <label>Primary rule input in {case['unit']} (try {case['limit']} then {case['limit']+1}) <input type=number min=0 name=value value="{escape(value)}"></label>
    <button>Run comparison</button></form><p>Keyword results</p><pre>{view(retrieve(query,case['documents'],case['concepts'],1))}</pre>
    <b>2 · Inspect the selected answer</b><pre>{view(result)}</pre>
    <p>Verify the source before interpreting a rule. Only the first document has a numerical rule.</p>
    <details><summary>Inspect the prompt for an LLM</summary><pre>{escape(prompt(query,result.get('source','')+' '+result.get('passage','')))}</pre></details>
    <h3>3 · Simulate reviewer choice</h3><select onchange="document.getElementById('status').textContent=this.value">{''.join(f'<option value="{escape(simulate(result,k))}">{k}</option>' for k in ('pending','approve','reject','timeout'))}</select><p id=status>{escape(simulate(result))}</p></section>
    <details><summary>Read all three fictional sources</summary><pre>{view(case['documents'])}</pre></details>
    <section><b>4 · Compare the five fixed questions</b>{report}<p>These scores cover retrieval only. Record new questions separately in submissions/observations.csv.</p><button onclick="print()">Print or save PDF</button></section>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            args={k:v[0] for k,v in parse_qs(urlsplit(self.path).query).items()}
            data=page(args).encode()
        except (ValueError,KeyError,OverflowError):
            self.send_error(400,'Reset the project and check inputs')
            return
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(data)

if __name__=='__main__':
    print('Open http://127.0.0.1:8765 in your browser. Ctrl+C stops the lab.',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
