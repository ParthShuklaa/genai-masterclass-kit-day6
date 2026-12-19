import unittest
from app import *
from urllib.request import urlopen
from urllib.parse import urlencode
class Lab(unittest.TestCase):
    def test_all(self):
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        def result(**p):
            html=urlopen('http://127.0.0.1:%s/?'%server.server_port+urlencode(p)).read().decode()
            return html.split('<article>')[-1].split('</article>')[0]
        try:
            for key,d in domains.items():
                self.assertIn(key+'-1',result(d=key))
                self.assertIn('No match',result(d=key,q='lunar eclipse'))
                self.assertIn(key+'-1',result(d=key,q='new wording',extra='new wording'))
                self.assertIn(key+'-2',result(d=key,q=d['other'],a=1,k=1))
                self.assertIn('No match',result(d=key,c=1,a=.5))
        finally:
            server.shutdown()
            server.server_close()
if __name__=='__main__':unittest.main()
