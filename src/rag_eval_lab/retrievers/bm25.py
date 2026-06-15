import math
from collections import Counter, defaultdict
from typing import List
from ..schema import Chunk, SearchResult
from ..text_utils import tokenize

class BM25Retriever:
    def __init__(self, chunks: List[Chunk], k1: float = 1.5, b: float = 0.75):
        self.chunks = chunks
        self.k1 = k1
        self.b = b
        self.docs_tokens = [tokenize(c.title + ' ' + c.text) for c in chunks]
        self.doc_lens = [len(toks) for toks in self.docs_tokens]
        self.avgdl = sum(self.doc_lens) / max(1, len(self.doc_lens))
        self.tf = [Counter(toks) for toks in self.docs_tokens]
        df = defaultdict(int)
        for toks in self.docs_tokens:
            for t in set(toks):
                df[t] += 1
        n = len(chunks)
        self.idf = {t: math.log(1 + (n - d + 0.5) / (d + 0.5)) for t, d in df.items()}

    def search(self, query: str, top_k: int = 5) -> List[SearchResult]:
        q_tokens = tokenize(query)
        scores = []
        for i, chunk in enumerate(self.chunks):
            score = 0.0
            dl = self.doc_lens[i] or 1
            tf_doc = self.tf[i]
            for t in q_tokens:
                if t not in tf_doc:
                    continue
                idf = self.idf.get(t, 0.0)
                freq = tf_doc[t]
                denom = freq + self.k1 * (1 - self.b + self.b * dl / (self.avgdl or 1))
                score += idf * (freq * (self.k1 + 1)) / denom
            # exact product id boost
            if 'pb100' in query.lower() and chunk.product_id == 'PB100': score += 0.8
            if 'pb200' in query.lower() and chunk.product_id == 'PB200': score += 0.8
            if 'pb300' in query.lower() and chunk.product_id == 'PB300': score += 0.8
            scores.append((score, chunk))
        scores.sort(key=lambda x: x[0], reverse=True)
        return [SearchResult(chunk=c, score=round(s, 6), rank=i+1, strategy='bm25') for i, (s, c) in enumerate(scores[:top_k])]
