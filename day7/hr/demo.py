from search import *
case=json.loads(Path(__file__).with_name('hr.json').read_text())
docs,glossary=case['documents'],case['concepts']
question='Can a supplier give me a present?'

def policy(value):
    if value is None:return 'Ask the gift value'
    if type(value)!=int or value<0:return 'Enter whole nonnegative rupees'
    return case['low'] if value<=case['limit'] else case['high']

def compare(q, concepts):
    print(q)
    for a in (0,.5,.8,1):
        print('alpha',a,retrieve(q,docs,concepts,a) or 'No evidence')

if __name__=='__main__':
    import sys
    compare(' '.join(sys.argv[1:]) or question,glossary)
    print('Separate HR-1 rule check, only after confirming a vendor gift')
    for n in (None,2000,2001):print(n,policy(n))
    for a in [1,.5,0]:
        print('Correct out of 5 at',a,sum(x['passed'] for x in evaluate(case,glossary,a)))
