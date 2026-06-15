# RAG Evaluation Lab 项目交付说明

项目名称：面向 RAG 应用的自动化评测与检索优化平台  
GitHub 仓库建议名：`rag-eval-lab`

## 已完成内容

- 评测集：65 条 query，覆盖商品咨询、售后政策、故障排查、工具调用和拒答场景。
- 知识库：24 个 chunk，包含 FAQ、商品信息、售后政策、物流规则、故障 SOP、mock tool 数据。
- 检索策略：BM25、TF-IDF、Hybrid RRF、Hybrid RRF + Lightweight Rerank。
- 评估指标：Hit@1、Hit@3、Hit@5、MRR、Route Accuracy、Tool Call Accuracy、Reject Accuracy、Avg Latency、P95 Latency。
- Bad Case：自动识别 wrong_route、false_accept_should_reject、correct_chunk_not_retrieved 等失败类型。
- 工程化：Streamlit 页面、FastAPI 接口、脚本化运行、pytest 测试、GitHub Actions、Dockerfile。
- 展示材料：README、架构文档、指标解释、面试问答、简历写法、GitHub 上传指南、Demo 截图。

## 当前最佳实验结果

| Metric | Value |
|---|---:|
| Number of Queries | 65 |
| Hit@1 | 0.8889 |
| Hit@3 | 0.9556 |
| Hit@5 | 0.9556 |
| MRR | 0.9185 |
| Route Accuracy | 0.9231 |
| Reject Accuracy | 0.9000 |
| P95 Latency | 2.016 ms |
| Bad Case Count | 5 |

## 本地运行顺序

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-py313.txt
python scripts/00_check_env.py
python scripts/01_build_dataset.py
python scripts/02_run_experiment.py
python scripts/03_compare_experiments.py
streamlit run app/streamlit_app.py
```

FastAPI：

```bash
python -m uvicorn app.fastapi_app:app --reload --port 8001
```

访问：`http://127.0.0.1:8001/docs`

## GitHub 上传建议

```bash
git init
git add .
git commit -m "init rag evaluation lab"
git branch -M main
git remote add origin https://github.com/wuzhoulin0-crypto/rag-eval-lab.git
git push -u origin main
```

不要上传 `.venv/`、`.env`、真实 API Key、真实业务数据。
