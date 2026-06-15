import math
from collections import Counter, defaultdict
from typing import List, Dict
from ..schema import Chunk, SearchResult
from ..text_utils import tokenize

class TfidfRetriever:
    def __init__(self, chunks: List[Chunk]):
        self.chunks = chunks
        self.docs_tokens = [tokenize(c.title + ' ' + c.text) for c in chunks]
        df = defaultdict(int)
        for toks in self.docs_tokens:
            for t in set(toks): df[t] += 1
        n = len(chunks)
        self.idf = {t: math.log((n + 1) / (d + 1)) + 1 for t, d in df.items()}
        self.vectors = [self._vectorize_tokens(toks) for toks in self.docs_tokens]
        self.norms = [math.sqrt(sum(v*v for v in vec.values())) or 1.0 for vec in self.vectors]

    def _vectorize_tokens(self, toks) -> Dict[str, float]:
        cnt = Counter(toks)
        total = sum(cnt.values()) or 1
        return {t: (freq / total) * self.idf.get(t, 0.0) for t, freq in cnt.items()}

    def search(self, query: str, top_k: int = 5) -> List[SearchResult]:
        q_vec = self._vectorize_tokens(tokenize(query))
        q_norm = math.sqrt(sum(v*v for v in q_vec.values())) or 1.0
        scores = []
        for vec, norm, chunk in zip(self.vectors, self.norms, self.chunks):
            dot = sum(q_vec.get(t, 0.0) * vec.get(t, 0.0) for t in q_vec)
            score = dot / (q_norm * norm)
            if 'pb100' in query.lower() and chunk.product_id == 'PB100': score += 0.08
            if 'pb200' in query.lower() and chunk.product_id == 'PB200': score += 0.08
            if 'pb300' in query.lower() and chunk.product_id == 'PB300': score += 0.08
            scores.append((score, chunk))
        scores.sort(key=lambda x: x[0], reverse=True)
        return [SearchResult(chunk=c, score=round(s, 6), rank=i+1, strategy='tfidf') for i, (s, c) in enumerate(scores[:top_k])]
