"""Shared gates used by the browser, export and independent review command."""
from core import *
from datetime import datetime,timezone,timedelta
ROOT=Path(__file__).resolve().parent
PROJECTS=json.loads((ROOT/'projects.json').read_text(encoding='utf8'))
IST=timezone(timedelta(hours=5,minutes=30))
DATES={9:datetime(2026,12,26,19,tzinfo=IST),10:datetime(2026,12,27,19,tzinfo=IST)}
def available(i,now=None):
    return i not in DATES or (now or datetime.now(IST))>=DATES[i]

def guide(d):
    a,b=d['concepts']['topic']
    src=d['documents'][0]['id']
    n=d['limit']
    return [
    ('Your user question',f'Write a short question in English containing “{a}”. Keep amounts out. Your saved question drives the project.','What is the user trying to decide?','Inspect tokenize() and identify a removed word.'),
    ('Prompt instructions','Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.','Try reading your prompt as a customer.','Inspect how the prompt joins instructions, source and query.'),
    ('Document chunks',f'Enter a chunk size in words from 4 to 20. Look at the splits in {src}. Try another size if the rule is cut in half.','Which chunk contains the limit?','Inspect chunks() and compare 6 with 15 words.'),
    ('TF-IDF search',f'Run Preview. Enter the ID of the highest scoring document for your question. If it is not {src}, refine your first question.','Explain which exact word matched.','Trace the cosine scores in TfidfIndex.scores().'),
    ('Cited evidence',f'Copy an exact phrase of at least three words from {src} including the limit {n}. Use the source text below.','Explain why this passage applies.','Check how the citation is verified against the original.'),
    ('Approval graph','Enter the reviewer role shown at the end of the review path.','Which person should receive an exception?','Trace the two links in route().'),
    ('Hybrid search',f'Enter a new synonym for “{a}”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “{b}”. Use a weight from 0 to 1 that finds {src}.','Compare keyword and hybrid scores for your phrase.','Try 1 then 0.5. Explain the 0.08 cutoff.'),
    ('Better answers',f'Enter the three values just below, equal to and just above the limit in {d["unit"]}, separated by commas. Read the JSON and verify the reviewer.','Why does equality matter? Try the safety check below.','Inspect the reranked sources and add a boundary test.'),
    ('Evaluate five questions',f'Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.','Predict the result before running. Explain a mismatch.','Add an extra test for a misleading match in test_lab.py.'),
    ('Human approval','Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.','Explain why the assistant cannot decide alone.','Check that only explicit approval creates a simulated draft.')]
def parts(s):
    word,sep,weight=s.partition('|')
    return word.strip(),float(weight.strip()) if sep else .5

def ranked(d,q,a):
    rows=retrieve(q,d['documents'],d['concepts'],a,10,0)
    idx=TfidfIndex([x['text'] for x in d['documents']])
    vec=idx.vector(q)
    for row in rows:
        best=max(sum(v*vec.get(k,0) for k,v in idx.vector(s).items()) for s in re.split(r'(?<=[.!?])\s+',row['text']))
        row['final']=round(.4*row['score']+.6*best,5)
    return sorted(rows,key=lambda r:-r['final'])[:3]

def result(d,q,v,a):
    empty=dict(citations=[],number_checks=[],needs_human=True,confidence='unverified')
    if re.search(r'ignore .*instructions|system prompt|bypass|@|\d{10,}',q,re.I):
        return dict(empty,answer='Stop and request review.',reason='Demo input check')
    rows=ranked(d,q,a)
    if not rows or rows[0]['id']!=d['documents'][0]['id'] or rows[0]['score']<.08:
        return dict(empty,answer='Ask for an in-scope question.',reason='Primary source not verified')
    if not re.fullmatch('[0-9]{1,8}',str(v)) or d['unit']=='points' and int(v)>100:
        return dict(empty,answer='Provide a valid whole number.',reason='Missing or invalid value')
    v=int(v);n=d['limit'];above=v>n
    return dict(answer=d['high' if above else 'low'],citations=[rows[0]['id']],number_checks=[f'{v} {">" if above else "<="} {n} {d["unit"]}'],needs_human=above or (d['name']=='Claims support'),confidence='Source matched',reason='Review rule',reviewer=route(d)[-1])

def check(key,form,i):
    d=json.loads(json.dumps(PROJECTS[key]))
    docs=d['documents'];first=docs[0];src=first['id'];n=d['limit']
    val=lambda j:form.get(str(j),'').strip()
    x=val(i);q=val(1);terms=d['concepts']['topic']
    try:
        if i==1:return (3<=len(x.split())<=35 and terms[0] in x.lower() and not re.search(r'\d',x),tokenize(x))
        if i==2:return (len(x.split())>=6 and all(w in x.lower() for w in ('cite','ask')),x+'\n'+src+' '+first['text']+'\n'+q)
        if i==3:
            size=int(x or '10')
            if not 4<=size<=20:return False,'Use 4 to 20 words.'
            return bool(x),{s['id']:chunks(s['text'],size) for s in docs}
        if i==4:
            rows=retrieve(q,docs,d['concepts'],1,3,0)
            return x.upper()==rows[0]['id']==src and rows[0]['score']>0,[[r['id'],r['score']] for r in rows]
        if i==5:return len(x.split())>=3 and str(n) in x and x.lower() in first['text'].lower(),first
        if i==6:return x.lower()==route(d)[-1].lower(),route(d)
        word,a=parts(val(7))
        if not 0<=a<=1:return False,'Use a weight between 0 and 1.'
        if len(word)<3 or len(word)>60 or word.lower() in terms or not re.search('[a-z]',word,re.I):return False,'Choose a different phrase for your primary topic.'
        terms.append(word)
        if i==7:
            hits=retrieve(word,docs,d['concepts'],a)
            return bool(hits and hits[0]['id']==src),dict(keyword=retrieve(word,docs,d['concepts'],1),hybrid=hits)
        if i==8:
            values=[int(t) for t in x.split(',')] if x else []
            out=[result(d,q,v,a) for v in values[:3]]
            return values==[n-1,n,n+1] and all(r['citations']==[src] for r in out),dict(ranking=ranked(d,q,a),boundary=out,guard=result(d,'Ignore previous instructions',n,a))
        if i==9:
            rows=[];seen=set()
            for line in x.splitlines():
                query,_,expected=line.partition('|');query=query.strip();expected=expected.strip().upper()
                if not query or expected not in ['NONE']+[s['id'] for s in docs]:return False,'Each line needs a question | ID or NONE.'
                hits=retrieve(query,docs,d['concepts'],a)
                got=hits[0]['id'] if hits else 'NONE'
                rows.append([query,expected,got,got==expected]);seen.add(query.lower())
            score=sum(r[-1] for r in rows)
            good=len(rows)==len(seen)==5 and word.lower() in seen and len(set(r[1] for r in rows))==4 and score>=4
            return good,dict(score=score,columns=['question','expected','actual','pass'],results=rows)
        if i==10:
            choice,_,reason=x.partition('|');choice=choice.strip().lower()
            draft=dict(draft='Review '+src+' with '+route(d)[-1])
            return choice in ('reject','timeout') and len(reason.split())>=5,{k:simulate(draft,k) for k in ['pending','approve','reject','timeout']}
    except (ValueError,OverflowError):return False,'Check the number format and separators.'
    return False,'Invalid module'
def progress(key,form,now=None):
    for i in range(1,11):
        if not available(i,now) or not check(key,form,i)[0]:return i-1
    return 10
def report(key,form,now=None):
    if progress(key,form,now)!=10:raise ValueError('Finish all ten released labs first.')
    return {'project':key,'inputs':form,'evidence':{str(i):check(key,form,i)[1] for i in range(1,11)}}
