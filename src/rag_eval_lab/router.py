from .text_utils import normalize_product_id

REJECT_KEYWORDS = ['天气', '股票', '电影', '旅游', '世界杯', '数学题', '爬虫', '写一首诗', '日本会下雨']
TOOL_KEYWORDS = ['库存', '有货', '现货', '缺货', '订单', '物流', '发货', '出库', '送达', '到哪里']

def route_query(query: str) -> str:
    q = query.lower()
    if any(k in query for k in REJECT_KEYWORDS):
        return 'reject'
    if any(k in query for k in TOOL_KEYWORDS):
        if normalize_product_id(query) or 'od' in q or '订单' in query:
            return 'tool'
    return 'rag'
