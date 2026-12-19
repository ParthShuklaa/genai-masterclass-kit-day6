from demo import *
def search(query,docs,concepts,alpha=.5):
    # TODO 1: pass the selected keyword weight instead of 1.
    # TODO 2: change the cutoff to 0.08 so irrelevant results are removed.
    return retrieve(query,docs,concepts,alpha=1,min_score=0)
if __name__=='__main__':
    rows=evaluate(case,glossary,.5,search)
    for row in rows:print(row)
    print(sum(x['passed'] for x in rows),'/ 5')
    # TODO 3: test souvenir and a use of present as a verb.
