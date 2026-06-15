# RAG Evaluation Lab · 面向 RAG 应用的自动化评测与检索优化平台

这个项目是一个用于 RAG 应用评测、检索策略对比和 bad case 分析的实验平台。它不是普通问答 Demo，而是用于回答这些问题：

- RAG 检索到底准不准？
- BM25、TF-IDF、Hybrid RRF、Rerank 哪种策略效果更好？
- 正确 chunk 没命中，是召回问题、排序问题，还是路由问题？
- 换检索策略后 Hit@K、MRR、延迟有没有变化？

## 项目亮点

- 支持 BM25、TF-IDF、Hybrid Retrieval、RRF Fusion、Lightweight Rerank 多种策略。
- 支持 Hit@1、Hit@3、Hit@5、MRR、Route Accuracy、Reject Accuracy、Avg Latency、P95 Latency 等指标。
- 支持 bad case 自动归因，包括正确 chunk 未召回、排序靠后、路由错误、拒答错误等。
- 支持实验版本管理，每次实验保存参数、指标、top-k 检索结果和 trace。
- 提供 Streamlit 可视化页面、FastAPI 接口、脚本化运行、HTML 报告和 SVG 图表。

## 技术栈

Python 3.13、Streamlit、FastAPI、BM25、TF-IDF、RRF、Pydantic、Pytest、GitHub Actions。

> 为了兼容 Python 3.13，默认实现使用轻量 BM25 / TF-IDF / RRF。后续可以替换为 BGE Embedding、FAISS / Milvus、Cross-Encoder Reranker。

## 项目结构

```text
rag-eval-lab/
├── app/                      # Streamlit 页面和 FastAPI 接口
├── src/rag_eval_lab/          # 核心代码
├── data/documents/            # 文档 chunk 数据
├── data/eval/                 # 评测集
├── experiments/               # 实验结果 JSON
├── outputs/                   # summary、bad case、报告和图表
├── scripts/                   # 一键运行脚本
├── docs/                      # 架构、指标、面试问答
└── tests/                     # 单元测试
```

## 快速开始

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-py313.txt
```

检查环境和数据：

```bash
python scripts/00_check_env.py
python scripts/01_build_dataset.py
```

运行全部实验：

```bash
python scripts/02_run_experiment.py
python scripts/03_compare_experiments.py
```

启动可视化页面：

```bash
streamlit run app/streamlit_app.py
```

启动 API：

```bash
uvicorn app.fastapi_app:app --reload --port 8000
```

打开接口文档：

```text
http://127.0.0.1:8000/docs
```

## 当前实验结果

生成的结果文件位于：

- `outputs/summary.csv`
- `outputs/summary.json`
- `outputs/bad_cases_*.md`
- `outputs/comparison_report.html`
- `outputs/charts/strategy_comparison.svg`

![Strategy Comparison](outputs/charts/strategy_comparison.svg)



## Demo Screenshots

### 1. Streamlit 指标总览

![Metrics Overview](docs/images/demo_metrics_overview.png)

### 2. Bad Case 自动归因

![Bad Cases Top](docs/images/demo_bad_cases_top.png)

![Bad Cases Bottom](docs/images/demo_bad_cases_bottom.png)

### 3. 单条 Query 检索分析

![Query Inspection](docs/images/demo_query_inspection.png)

### 4. FastAPI 接口文档

![API Health](docs/images/demo_api_health.png)

![API Run Endpoint](docs/images/demo_api_run_endpoint.png)

![API Query Endpoint](docs/images/demo_api_query_endpoint.png)

## Evaluation Summary

| Metric | Value |
|---|---:|
| Number of Queries | 65 |
| RAG Queries | 45 |
| Hit@1 | 0.8889 |
| Hit@3 | 0.9556 |
| Hit@5 | 0.9556 |
| MRR | 0.9185 |
| Route Accuracy | 0.9231 |
| Tool Call Accuracy | 0.8000 |
| Reject Accuracy | 0.9000 |
| Avg Latency | 0.934 ms |
| P95 Latency | 2.016 ms |
| Bad Case Count | 5 |

## Recommended GitHub Repository Name

```text
rag-eval-lab
```

## 简历写法

**项目名称：面向 RAG 应用的自动化评测与检索优化平台**

针对 RAG 应用中检索效果难以量化、参数调整缺少回归验证、bad case 分析依赖人工的问题，设计并实现一套 RAG 自动化评测与检索优化平台。系统支持评测集管理、多检索策略实验、指标计算、实验结果对比、bad case 自动归因和报告导出，用于分析不同召回、融合排序和 rerank 策略对检索效果的影响。

## GitHub 展示建议

运行 Streamlit 后建议截图：

1. 实验指标面板
2. 策略对比图
3. Bad Case 列表
4. 单条 Query 检索详情
5. FastAPI `/docs` 页面

截图放到 `docs/images/`，并在 README 中补充展示。
