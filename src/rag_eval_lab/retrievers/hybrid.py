from typing import List
from ..schema import Chunk, SearchResult
from .bm25 import BM25Retriever
from .tfidf import TfidfRetriever
from .rrf import rrf_fuse
from .reranker import lightweight_rerank

class HybridRetriever:
    def __init__(self, chunks: List[Chunk], strategy: str = 'hybrid_rrf', rerank: bool = False):
        self.strategy = strategy
        self.rerank = rerank
        self.bm25 = BM25Retriever(chunks)
        self.tfidf = TfidfRetriever(chunks)

    def search(self, query: str, top_k: int = 5) -> List[SearchResult]:
        if self.strategy == 'bm25':
            results = self.bm25.search(query, top_k=top_k)
        elif self.strategy == 'tfidf':
            results = self.tfidf.search(query, top_k=top_k)
        else:
            results = rrf_fuse([self.bm25.search(query, top_k=20), self.tfidf.search(query, top_k=20)], top_k=top_k)
        if self.rerank:
            results = lightweight_rerank(query, results, top_k=top_k)
        return results
