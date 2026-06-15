from collections import defaultdict
from typing import Iterable, List
from ..schema import SearchResult

def rrf_fuse(result_lists: Iterable[List[SearchResult]], top_k: int = 5, k: int = 60) -> List[SearchResult]:
    score_map = defaultdict(float)
    chunk_map = {}
    strategies = defaultdict(list)
    for results in result_lists:
        for r in results:
            cid = r.chunk.chunk_id
            score_map[cid] += 1.0 / (k + r.rank)
            chunk_map[cid] = r.chunk
            strategies[cid].append(r.strategy)
    ranked = sorted(score_map.items(), key=lambda x: x[1], reverse=True)[:top_k]
    return [SearchResult(chunk=chunk_map[cid], score=round(score, 6), rank=i+1, strategy='rrf(' + '+'.join(sorted(set(strategies[cid]))) + ')') for i, (cid, score) in enumerate(ranked)]
