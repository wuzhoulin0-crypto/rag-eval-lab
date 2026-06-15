check:
	python scripts/00_check_env.py

build:
	python scripts/01_build_dataset.py

run:
	python scripts/02_run_experiment.py
	python scripts/03_compare_experiments.py

app:
	streamlit run app/streamlit_app.py

api:
	uvicorn app.fastapi_app:app --reload --port 8000
