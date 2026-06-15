from typing import List
from ..schema import SearchResult

KEYWORD_HINTS = {
    'after_sales': ['退货','退款','换货','保修','售后','发票'],
    'troubleshooting': ['无法','怎么办','故障','发热','烫手','没反应','充不进'],
    'flight': ['飞机','航空','托运','随身'],
    'product': ['快充','输出','容量','颜色','数据线','type-c','插头'],
}

def lightweight_rerank(query: str, results: List[SearchResult], top_k: int = 5) -> List[SearchResult]:
    q = query.lower()
    rescored = []
    for r in results:
        score = r.score
        text = (r.chunk.title + ' ' + r.chunk.text).lower()
        # exact title words and product boost
        for token in ['pb100','pb200','pb300','20w','22.5w','100wh','type-c']:
            if token in q and token in text:
                score += 0.08
        for group, hints in KEYWORD_HINTS.items():
            if any(h.lower() in q for h in hints) and any(h.lower() in text for h in hints):
                score += 0.05
        rescored.append((score, r))
    rescored.sort(key=lambda x: x[0], reverse=True)
    return [SearchResult(chunk=r.chunk, score=round(s, 6), rank=i+1, strategy=r.strategy + '+rerank') for i, (s, r) in enumerate(rescored[:top_k])]
