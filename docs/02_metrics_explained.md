# 指标解释

- Hit@1：正确 chunk 是否排在第一位。
- Hit@3：正确 chunk 是否出现在 top 3。
- Hit@5：正确 chunk 是否出现在 top 5。
- MRR：正确 chunk 排名越靠前，分数越高。
- Route Accuracy：路由是否与 expected_route 一致。
- Reject Accuracy：无关问题是否被正确拒答。
- Tool Call Accuracy：工具类问题是否正确走 tool route。
- Avg Latency：平均处理耗时。
- P95 Latency：95% 请求的耗时上界。

这些指标用于判断一次 RAG 优化是否真的有效，而不是只凭主观感觉。
