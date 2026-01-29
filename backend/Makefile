.PHONY: help install dev test lint format clean docker-up docker-down seed

help:
	@echo "Available commands:"
	@echo "  make install       - Install dependencies"
	@echo "  make dev           - Run development server"
	@echo "  make test          - Run tests"
	@echo "  make lint          - Run linting"
	@echo "  make format        - Format code"
	@echo "  make clean         - Clean cache files"
	@echo "  make docker-up     - Start Docker containers"
	@echo "  make docker-down   - Stop Docker containers"
	@echo "  make seed          - Seed database with sample data"

install:
	pip install -r requirements.txt

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest -v --cov=app --cov-report=html

lint:
	flake8 app/
	mypy app/

format:
	black app/
	isort app/

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

seed:
	python -m app.scripts.seed_database

migrate:
	@echo "MongoDB doesn't require migrations, but you can run custom scripts here"

backup:
	@echo "Creating MongoDB backup..."
	docker-compose exec mongodb mongodump --out=/backups/backup_$(shell date +%Y%m%d_%H%M%S)

restore:
	@echo "Restoring MongoDB from backup..."
	@echo "Usage: make restore BACKUP=backup_20240129_120000"
	docker-compose exec mongodb mongorestore /backups/$(BACKUP)
