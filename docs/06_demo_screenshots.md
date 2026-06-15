# Demo Screenshots

本项目已整理以下截图，方便 GitHub README 展示和面试讲解：

| 文件 | 说明 |
|---|---|
| `docs/images/demo_metrics_overview.png` | Streamlit 实验指标总览，展示 Hit@K、MRR、Route Accuracy、Reject Accuracy、P95 延迟等核心指标。 |
| `docs/images/demo_bad_cases_top.png` | Bad Case 自动归因列表，展示 wrong_route、false_accept_should_reject 等失败类型。 |
| `docs/images/demo_bad_cases_bottom.png` | Bad Case 更多样例，展示工具路由和 RAG 路由的错误案例。 |
| `docs/images/demo_query_inspection.png` | 单条 Query 检索分析，展示 expected route、expected chunk 和 top-k 检索结果。 |
| `docs/images/demo_api_health.png` | FastAPI `/health` 接口测试结果。 |
| `docs/images/demo_api_run_endpoint.png` | FastAPI `/experiments/run` 实验运行接口。 |
| `docs/images/demo_api_run_schema.png` | FastAPI 请求参数 Schema。 |
| `docs/images/demo_api_query_endpoint.png` | FastAPI `/query/search` 单条检索接口。 |
| `docs/images/demo_api_schema_models.png` | FastAPI Schema Models 页面。 |

这些截图说明项目不只是命令行脚本，而是包含可视化实验页面、接口文档和可复现实验结果的完整工程项目。
