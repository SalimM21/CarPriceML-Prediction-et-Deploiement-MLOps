# ==============================
# Variables
# ==============================
PYTHON=python
PIP=pip
DOCKER_COMPOSE=docker-compose
VENV=.venv

# ==============================
# Création et activation de l'environnement virtuel
# ==============================
venv:
	$(PYTHON) -m venv $(VENV)
	@echo "Environnement virtuel créé : $(VENV)"
	@echo "Activez-le avec : source $(VENV)/bin/activate (Linux/Mac) ou $(VENV)\Scripts\activate (Windows)"

install: venv
	$(VENV)/bin/$(PIP) install --upgrade pip
	$(VENV)/bin/$(PIP) install -r requirements.txt
	@echo "Dépendances installées."

# ==============================
# Data / Pipeline
# ==============================
train:
	$(VENV)/bin/$(PYTHON) notebooks/02_training.ipynb

evaluate:
	$(VENV)/bin/$(PYTHON) pipeline/evaluate_model.py

# ==============================
# Tests
# ==============================
test:
	$(VENV)/bin/pytest --maxfail=1 --disable-warnings -q

# ==============================
# Docker
# ==============================
docker-up:
	$(DOCKER_COMPOSE) -f docker/docker-compose.yml up --build

docker-down:
	$(DOCKER_COMPOSE) -f docker/docker-compose.yml down

docker-logs:
	$(DOCKER_COMPOSE) -f docker/docker-compose.yml logs -f

# ==============================
# Nettoyage
# ==============================
clean:
	rm -rf __pycache__ $(VENV)
	find . -type d -name "__pycache__" -exec rm -r {} +
	@echo "Nettoyage terminé."

# ==============================
# Commandes rapides
# ==============================
help:
	@echo "Usage : make [command]"
	@echo ""
	@echo "Commands:"
	@echo "  venv           : Créer un environnement virtuel Python"
	@echo "  install        : Installer les dépendances Python"
	@echo "  train          : Entraîner le modèle ML"
	@echo "  evaluate       : Évaluer le modèle ML"
	@echo "  test           : Lancer les tests unitaires et d'intégration"
	@echo "  docker-up      : Lancer backend + frontend + monitoring via Docker Compose"
	@echo "  docker-down    : Arrêter les conteneurs Docker"
	@echo "  docker-logs    : Afficher les logs des conteneurs Docker"
	@echo "  clean          : Supprimer les caches et l'environnement virtuel"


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

run: run-api run-frontend