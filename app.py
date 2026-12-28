# app.py
# FastAPI — веб-фреймворк для создания HTTP-сервисов.
# Pydantic — для валидации входных данных (проверяет, что пришло 4 числа).
from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

# Создаём приложение.
app = FastAPI()

# Обучаем модель при старте (упрощённо).
# В реальном MLOps модель загружается из реестра (MLflow),
# а не обучается при каждом старте.
iris = load_iris()
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(iris.data, iris.target)

# Описываем схему входных данных.
# features — список из 4 чисел (4 признака ириса).
class Features(BaseModel):
    features: list[float]

# POST /predict — эндпоинт для предсказания.
# Принимает JSON, возвращает класс.
@app.post("/predict")
def predict(f: Features):
    # Преобразуем список в numpy-массив формы (1, 4).
    arr = np.array(f.features).reshape(1, -1)
    # Предсказываем.
    pred = model.predict(arr)[0]
    # Возвращаем номер класса и его имя.
    return {"prediction": int(pred), "class": iris.target_names[pred]}
