from lab import *
from urllib.parse import parse_qs,urlsplit
from http.server import BaseHTTPRequestHandler,HTTPServer
from html import escape as e
import webbrowser,threading,secrets
TOKEN=secrets.token_hex(16)
WORK=ROOT/'my_work'
def load(key):
    path=WORK/(key+'.json')
    return json.loads(path.read_text(encoding='utf8')) if path.exists() else {}
def write(path,obj):
    path.parent.mkdir(exist_ok=True)
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf8')
    tmp.replace(path)
def block(obj):return '<pre>'+e(json.dumps(obj,indent=2,ensure_ascii=False))+'</pre>'
def hidden(d,i):
    return f'<input type=hidden name=d value="{d}"><input type=hidden name=i value="{i}"><input type=hidden name=token value="{TOKEN}">'
def page(p,post=False):
    k=p.get('d','hr')
    if k not in PROJECTS:raise ValueError
    d=PROJECTS[k];f=load(k);g=guide(d)
    done=progress(k,f);i=int(p.get('i',min(10,done+1)))
    if not 1<=i<=10:raise ValueError
    active=i<=done+1 and available(i)
    text=f.get(str(i),'');notice='';output='';play=''
    if post:
        if p.get('token')!=TOKEN:raise ValueError
        action=p.get('action','')
        if action=='export':
            alias=p.get('alias','learner').strip()
            if not re.fullmatch('[a-zA-Z0-9_-]{2,32}',alias):raise ValueError
            doc=report(k,f);write(ROOT/'submissions'/(alias+'-'+k+'.json'),doc)
            notice='Created submissions/'+alias+'-'+k+'.json. Review it before pushing. No upload was made.'
        elif action=='try' and done>=8:
            custom=json.loads(json.dumps(d));term,a=parts(f['7'])
            custom['concepts']['topic'].append(term)
            query=p.get('test','')
            out=result(custom,query,p.get('amount',''),a)
            if out['citations']:
                out['prompt_preview']=f['2']+'\nEvidence: '+out['citations'][0]+' '+f['5']+'\nQuestion: '+query
                out['review_path']=route(custom)
            play=block(out)
        elif active and action in ['save','preview']:
            text=p.get('work','').strip()
            if len(text)>1800:raise ValueError
            trial=dict(f);trial[str(i)]=text
            passed,out=check(k,trial,i)
            output=block(out)
            if action=='save':
                write(WORK/(k+'.json'),trial);f=trial;done=progress(k,f)
                notice='Saved and checked.' if passed else 'Draft saved. Check the task and output, then try again.'
            else:notice=('Check passed.' if passed else 'Keep working.')+' Preview only. Save to record your result.'
        else:raise ValueError
    elif active and text:output=block(check(k,f,i)[1])
    opts=''.join(f'<option value="{x}" {"selected" if k==x else ""}>{e(y["name"])}</option>' for x,y in sorted(PROJECTS.items()))
    nav=''
    for j,(title,*_) in enumerate(g,1):
        state='Done' if j<=done else DATES[j].strftime('%d Dec') if not available(j) else 'Next' if j==done+1 else 'Locked'
        nav+=f'<a class="{"sel" if j==i else ""}" href="?d={k}&i={j}">{j:02} &nbsp; {title} <small>{state}</small></a>'
    title,task,biz,dev=g[i-1];src=d['documents'][0]
    details=''.join(f'<p><b>{r["id"]}</b> · {e(r["text"])}</p>' for r in d['documents'])
    link=f'<a href="?d={k}&i={min(10,done+1)}">Continue to module {min(10,done+1):02}</a>' if done<10 else ''
    if active:
        body=f"""<p>{e(task)}</p><p><b>Policy reviewer</b> · {biz}<br><b>Programmer</b> · {dev}</p>
        <form method=post>{hidden(k,i)}<label for=work>Your entry</label>
        <textarea id=work name=work rows="{6 if i==9 else 3}" maxlength=1800>{e(text)}</textarea>
        <button name=action value=preview>Preview</button> <button class=primary name=action value=save>Save and check</button></form>
        {output}<p>{link}</p>"""
    else:
        body='<p>'+('Opens '+DATES[i].strftime('%d %B %Y at 7 pm IST')+'. Refresh this page after release. ' if not available(i) else '')+'Complete the preceding checks first.</p>'+link
    demo=''
    if done>=8:
        demo=f"""<article><h2>Try your assistant</h2><form method=post>{hidden(k,i)}<label>Question<input name=test value="{e(p.get('test',f['1']))}" maxlength=180></label>
        <label>Value in {d['unit']}<input name=amount value="{e(p.get('amount',str(d['limit'])))}" maxlength=10></label>
        <button name=action value=try>Run rule check</button></form>{play}</article>"""
    end='Final export opens when all ten modules pass. Your latest saved work is checked again before export.'
    if done==10:
        alias=alias if post and action=='export' else 'learner'
        end=f"""<form method=post>{hidden(k,i)}<label>Unique GitHub alias (replace learner)<input name=alias value="{alias}" pattern="[a-zA-Z0-9_-]{{2,32}}" required></label><button class=primary name=action value=export>Create submission file</button></form>
        <p>Review submissions/{alias}-{k}.json. Run the following from the capstone folder in your own fork. Use your own unique branch name.</p>
        <pre>python verify.py submissions/{alias}-{k}.json
git switch -c project-{k}-{alias}
git add submissions/{alias}-{k}.json
git diff --cached
git commit -m "Submit {k} capstone"
git push -u origin HEAD</pre>Open a pull request to ParthShuklaa/genai-masterclass-kit-day6, base capstone. Include your demo and one limitation. Re-export after edits."""
    return (ROOT/'index.html').read_text(encoding='utf8')%dict(options=opts,name=e(d['name']),done=done,nav=nav,title=f'{i:02} / {title}',body=body,docs=details,path=' → '.join(route(d)),demo=demo,notice=e(notice),end=end,key=k)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):self.respond(urlsplit(self.path).query,False)
    def do_POST(self):
        n=int(self.headers.get('Content-Length','0'))
        if not 0<n<=30000:return self.send_error(400)
        self.respond(self.rfile.read(n).decode(),True)
    def log_message(self,*args):pass
    def respond(self,query,post):
        try:data=page({k:v[0] for k,v in parse_qs(query,keep_blank_values=True).items()},post).encode()
        except (KeyError,ValueError):return self.send_error(400,'Check entries and release status. Reopen the app if it restarted.')
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
if __name__=='__main__':
    s=HTTPServer(('127.0.0.1',0),Handler)
    url='http://127.0.0.1:'+str(s.server_port)
    print('Open',url,'| Stop with Ctrl+C',flush=True)
    threading.Timer(.6,webbrowser.open,args=(url,)).start()
    s.serve_forever()
