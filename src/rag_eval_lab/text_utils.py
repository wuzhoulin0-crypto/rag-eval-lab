import re
from typing import List

_CJK_RE = re.compile(r'[一-鿿]+')
_ALNUM_RE = re.compile(r'[a-zA-Z0-9]+(?:[-_][a-zA-Z0-9]+)*')

DOMAIN_SYNONYMS = {
    '快充': ['快充', 'pd', '20w', '22.5w', '输出', '功率'],
    '飞机': ['飞机', '航空', '随身', '托运', '100wh'],
    '退货': ['退货', '退款', '无理由', '售后', '换货'],
    '保修': ['保修', '质保', '人为', '进水', '拆修'],
    '故障': ['故障', '无法', '充不进', '没反应', '发热', '烫手', '鼓包'],
    '库存': ['库存', '有货', '现货', '缺货', '仓库'],
    '订单': ['订单', '物流', '发货', '出库', '送达'],
}

def cjk_bigrams(text: str) -> List[str]:
    grams: List[str] = []
    for seg in _CJK_RE.findall(text):
        grams.extend(list(seg))
        if len(seg) >= 2:
            grams.extend(seg[i:i+2] for i in range(len(seg)-1))
    return grams

def tokenize(text: str) -> List[str]:
    text = text.lower()
    tokens: List[str] = []
    tokens.extend(_ALNUM_RE.findall(text))
    tokens.extend(cjk_bigrams(text))
    for key, syns in DOMAIN_SYNONYMS.items():
        if key in text or any(s in text for s in syns):
            tokens.append(key)
            tokens.extend(syns)
    return [t for t in tokens if t.strip()]

def normalize_product_id(text: str) -> str:
    m = re.search(r'PB\s*([0-9]{3})', text, re.I)
    return f'PB{m.group(1)}' if m else ''
