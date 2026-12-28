# MLOps Start

Простой сервис предсказания вида ириса, упакованный в Docker.

## Что внутри

- `train.py` — обучение модели RandomForest на датасете Iris
- `app.py` — FastAPI-сервис, принимающий POST /predict
- `Dockerfile` — упаковка сервиса в контейнер
- `requirements.txt` — зависимости Python

## Как запустить

```bash
docker build -t mlops-api .
docker run -d -p 8000:8000 --name mlops-api mlops-api
