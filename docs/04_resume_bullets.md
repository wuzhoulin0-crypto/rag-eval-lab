# 简历项目描述

项目名称：面向 RAG 应用的自动化评测与检索优化平台

技术栈：Python、Streamlit、FastAPI、BM25、TF-IDF、RRF、Pydantic、Pytest

项目简介：针对 RAG 应用中检索效果难以量化、参数调整缺少回归验证、bad case 分析依赖人工的问题，设计并实现一套 RAG 自动化评测与检索优化平台。系统支持评测集管理、多检索策略实验、指标计算、实验结果对比、bad case 自动归因和报告导出，用于分析不同召回、融合排序和 rerank 策略对检索效果的影响。

个人职责：

- 设计 RAG 评测数据格式，包含 query、expected_chunk_id、query_type、expected_route 和 reference_answer，用于支持商品咨询、售后政策、故障排查、工具调用和拒答等场景评测。
- 实现 BM25、TF-IDF、Hybrid Retrieval、RRF Fusion 等多种检索策略，并支持 top_k、rerank 开关等实验参数配置。
- 设计 Hit@1、Hit@3、Hit@5、MRR、Route Accuracy、Reject Accuracy、Avg Latency、P95 Latency 等指标，批量评估不同检索方案效果。
- 实现实验版本管理，将每次实验的参数配置、指标结果、top-k 检索结果和失败样例保存为 JSON / CSV，支持不同版本横向对比。
- 构建 bad case 自动分析模块，根据正确 chunk 未进入 top-k、召回命中但排序靠后、路由错误、拒答错误等类型对失败样例进行归因。
- 基于 Streamlit 构建可视化实验页面，展示指标对比表、策略对比图、失败样例列表和检索详情，辅助定位 RAG 系统优化方向。
