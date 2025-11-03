
run-api:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

run-frontend:
	streamlit run frontend/streamlit_app.py --server.port 8501

train:
	python pipeline/train_model.py

test:
	pytest -q

docker-up:
	docker compose -f docker/docker-compose.yml up --build
