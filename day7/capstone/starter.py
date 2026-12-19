"""Edit this file. Compare with core.py after your first attempt."""
from app import cases
from core import retrieve, evaluate

def search(query, docs, concepts, alpha=.5):
    # Day 7 TODO: replace the fixed keyword weight with the supplied weight.
    return retrieve(query, docs, concepts, 1)

def decision(case, value):
    # Day 8 TODO: handle missing input and apply the correct boundary.
    return case['low']

def review(choice):
    # Day 10 TODO: return True only for an explicit approve.
    return False

if __name__=='__main__':
    import sys
    c=cases[sys.argv[1] if len(sys.argv)>1 else 'hr']
    rows=evaluate(c,c['concepts'],retriever=search)
    for row in rows: print(row)
    n=c['limit']
    print('Retrieval:',sum(r['passed'] for r in rows),'/5')
    print('Boundary:',[decision(c,v) for v in [None,n,n+1]])
    print('Approval:',[review(v) for v in ['pending','reject','timeout','approve']])
    # Day 9 TODO: add five new labeled cases. Keep the original results.
