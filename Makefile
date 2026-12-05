
.PHONY: run dashboard test benchmark

run:
	python -m src.main

dashboard:
	PYTHONPATH=. streamlit run src/dashboard/app.py
test:
	python -m pytest -v

benchmark:
	python -m tests.benchmark_performance
