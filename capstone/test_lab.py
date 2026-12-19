import unittest,tempfile
from unittest.mock import patch
import app
from lab import *
def sample(key):
    d=PROJECTS[key];src=d['documents'][0];n=d['limit'];a=d['concepts']['topic'][0]
    questions=[]
    for row in d['documents']:
        questions.append(row['text']+' | '+row['id'])
    return dict(zip(map(str,range(1,11)),['What about '+a+'?', 'Please cite the rule and ask for missing information.', '10',src['id'],src['text'],route(d)[-1],'demo phrase | 0.5',f'{n-1},{n},{n+1}','\n'.join(questions+['demo phrase | '+src['id'],'lunar eclipse | NONE']),'timeout | No reviewer responded before the deadline.']))
class Lab(unittest.TestCase):
    def test_journey(self):
        for k in PROJECTS:
            with self.subTest(k=k):
                f=sample(k)
                for i in range(1,11):
                    self.assertTrue(check(k,f,i)[0],(k,i,check(k,f,i)[1]))
                for day,n in [(20,8),(26,9),(27,10)]:
                    t=datetime(2026,12,day,19,tzinfo=IST)
                    self.assertEqual(progress(k,f,t),n)
                    if n<10:
                        with self.assertRaises(ValueError):report(k,f,t)
                self.assertEqual(report(k,f,t)['project'],k)
                f['4']='wrong'
                with self.assertRaises(ValueError):report(k,f,t)
    def test_ui(self):
        with tempfile.TemporaryDirectory() as folder,patch.object(app,'WORK',Path(folder)/'my_work'),patch.object(app,'ROOT',Path(folder)),patch.dict(DATES,{9:datetime(2020,1,1,tzinfo=IST),10:datetime(2020,1,1,tzinfo=IST)}):
            (Path(folder)/'index.html').write_bytes((ROOT/'index.html').read_bytes())
            for key in PROJECTS:
                base=dict(d=key,token=app.TOKEN)
                for j,x in sample(key).items():
                    html=app.page(dict(base,i=j,action='save',work=x),True)
                    self.assertIn('Saved and checked',html)
                self.assertIn('10 of 10',app.page({'d':key}))
                app.page(dict(base,action='export'),True)
                self.assertEqual(json.loads((Path(folder)/'submissions'/('learner-'+key+'.json')).read_text(encoding='utf8')),report(key,sample(key)))
    def test_missing(self):
        for k in PROJECTS:
            for i in range(1,11):
                f=sample(k);f[str(i)]=''
                self.assertFalse(check(k,f,i)[0])
    def test_server(self):
        import threading,urllib.request,urllib.parse,urllib.error
        s=app.HTTPServer(('127.0.0.1',0),app.Handler)
        threading.Thread(target=s.serve_forever,daemon=True).start()
        url='http://127.0.0.1:'+str(s.server_port)
        try:
            for k in PROJECTS:
                self.assertIn('Your user question',urllib.request.urlopen(url+'/?d='+k).read().decode())
                with self.assertRaises(urllib.error.HTTPError):
                    urllib.request.urlopen(url,urllib.parse.urlencode({'d':k,'token':app.TOKEN,'action':'export'}).encode())
        finally:s.shutdown();s.server_close()
