# 系统架构

RAG Evaluation Lab 的目标不是直接回答用户问题，而是评估 RAG 检索系统的效果。

## 核心流程

1. 加载知识库 chunks 和评测集 eval_set。
2. 选择检索策略：BM25、TF-IDF、Hybrid RRF、Hybrid RRF + Rerank。
3. 对每个 query 进行路由判断：rag / tool / reject。
4. 对 rag 类 query 执行 top-k 检索。
5. 计算 Hit@K、MRR、Route Accuracy、Reject Accuracy 和延迟指标。
6. 对失败样例进行 bad case 归因。
7. 保存实验结果、trace、CSV、HTML 报告和图表。

## 设计取舍

- 默认不用大模型 API，避免 Demo 依赖外部服务，保证可复现。
- 默认不用 FAISS / Milvus，先用 Python 3.13 兼容的轻量实现跑通完整评测链路。
- 后续可替换 BGE Embedding + FAISS + Cross-Encoder Reranker。
