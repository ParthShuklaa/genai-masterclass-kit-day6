"""Dependency-free educational TF-IDF and concept search. Scores are not probabilities."""
import json, math, re
from collections import Counter
from pathlib import Path
STOP = set('a an the i my me can am is are it this that to from by for through within of and or with in on was were while do how what when where will much more'.split())

def tokenize(text):
    return [w for w in re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)*', text.lower()) if w not in STOP]

def to_concepts(text, concepts):
    pairs = sorted(((p.lower(), key) for key, phrases in concepts.items() for p in phrases), key=lambda x: -len(x[0]))
    if not pairs: return text.lower()
    mapping = dict(pairs)
    pattern = r'(?<!\w)(?:' + '|'.join(re.escape(p) for p, _ in pairs) + r')(?!\w)'
    return re.sub(pattern, lambda m: 'concept'+mapping[m.group()].lower(), text.lower())

class TfidfIndex:
    def __init__(self, texts):
        self.texts = list(texts)
        counts = Counter(t for s in self.texts for t in set(tokenize(s)))
        self.idf = {t: math.log((1+len(self.texts))/(1+n))+1 for t,n in counts.items()}
        self.vectors = [self.vector(s) for s in self.texts]
    def vector(self, text):
        v = {t: n*self.idf[t] for t,n in Counter(tokenize(text)).items() if t in self.idf}
        norm = math.sqrt(sum(x*x for x in v.values()))
        return {t:x/norm for t,x in v.items()} if norm else {}
    def scores(self, text):
        q = self.vector(text)
        return [sum(x*v.get(t,0) for t,x in q.items()) for v in self.vectors]

def retrieve(query, docs, concepts, alpha=.5, top_k=3, min_score=.08):
    if not 0 <= alpha <= 1: raise ValueError('alpha must be between 0 and 1')
    if top_k < 1: raise ValueError('top_k must be positive')
    raw = TfidfIndex([d['text'] for d in docs]).scores(query)
    meaning = TfidfIndex([to_concepts(d['text'], concepts) for d in docs]).scores(to_concepts(query, concepts))
    rows = [dict(d, keyword=round(k,5), meaning=round(m,5), score=round(alpha*k+(1-alpha)*m,5)) for d,k,m in zip(docs,raw,meaning)]
    return sorted([r for r in rows if r['score'] >= min_score], key=lambda r:(-r['score'],r['id']))[:top_k]

def evaluate(case, concepts, alpha=.5, retriever=retrieve):
    results=[]
    for x in case['questions']:
        hits=retriever(x['query'],case['documents'],concepts,alpha=alpha)
        actual=hits[0]['id'] if hits else None
        results.append(dict(x, actual=actual, passed=actual==x['expected']))
    return results

