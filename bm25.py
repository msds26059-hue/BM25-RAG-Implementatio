from __future__ import annotations
from collections import Counter
from math import log
from rag_common import tokenize

class BM25:
    """Simple Okapi BM25, with positive IDF and document length normalization."""
    def __init__(self, texts: list[str], k1: float=1.5, b: float=0.75):
        self.k1,self.b=k1,b
        self.tokens=[tokenize(t) for t in texts]
        self.freqs=[Counter(ts) for ts in self.tokens]
        self.n=len(texts)
        self.lengths=[len(ts) for ts in self.tokens]
        self.avgdl=sum(self.lengths)/max(1,self.n)
        dfs=Counter()
        for tokens in self.tokens: dfs.update(set(tokens))
        self.idf={term:log(1+(self.n-df+0.5)/(df+0.5)) for term,df in dfs.items()}

    def scores(self, query: str) -> list[float]:
        qterms=set(tokenize(query))
        scores=[]
        for freq,dl in zip(self.freqs,self.lengths):
            val=0.0
            for term in qterms:
                tf=freq.get(term,0)
                if tf:
                    denom=tf+self.k1*(1-self.b+self.b*dl/max(self.avgdl,1.0))
                    val+=self.idf[term]*(tf*(self.k1+1))/denom
            scores.append(val)
        return scores

def ranked(scores: list[float]) -> list[int]:
    return sorted(range(len(scores)), key=lambda idx:(-scores[idx],idx))
