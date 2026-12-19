from lab import *
import sys
if __name__=='__main__':
    try:
        doc=json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
        assert doc['project'] in PROJECTS and isinstance(doc['inputs'],dict)
        if doc!=report(doc['project'],doc['inputs']):raise ValueError('Evidence differs. Export again.')
    except Exception as ex:sys.exit('Review failed. '+str(ex))
    print('10 checks passed. Review business relevance and demonstration manually.')
