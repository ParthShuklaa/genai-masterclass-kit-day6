"""Optional programmer path. Replace the three TODOs, then add a new test."""
def blend(keyword,glossary,alpha):
    # TODO: compute the weighted average
    return None
def above_limit(value,limit):
    # TODO: equality is within the limit
    return None
def allowed(choice):
    # TODO: only approve can proceed
    return None
if __name__=='__main__':
    for fn,args,expected in [(blend,(.8,.4,.25),.5),(above_limit,(7,7),False),(above_limit,(8,7),True),(allowed,('timeout',),False),(allowed,('approve',),True)]:
        print(fn.__name__,args,'PASS' if fn(*args)==expected else 'TRY AGAIN')
