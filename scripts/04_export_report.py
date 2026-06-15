from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
summary = ROOT / 'outputs' / 'summary.csv'
report = ROOT / 'outputs' / 'comparison_report.html'
print('GitHub ready files:')
for p in ['README.md', 'docs/01_architecture.md', 'docs/02_metrics_explained.md', 'docs/03_interview_qna.md', 'outputs/summary.csv', 'outputs/comparison_report.html', 'outputs/charts/strategy_comparison.svg']:
    print('[OK]' if (ROOT/p).exists() else '[MISS]', p)
print('Next: run `streamlit run app/streamlit_app.py` and take screenshots for docs/images/.')
