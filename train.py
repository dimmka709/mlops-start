# train.py
# Импортируем библиотеки.
# pandas — для работы с таблицами (в реальных проектах данные приходят в CSV/Parquet).
# sklearn — для модели и метрик.
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Загрузить данные.
# В реальном MLOps данные приходят из БД/озера данных,
# но для первого шага используем встроенный датасет.
iris = load_iris()
X, y = iris.data, iris.target

# 2. Разделить на train/test.
# random_state=42 — фиксирует случайность, чтобы результат был воспроизводим.
# Зачем: в MLOps воспроизводимость — ключевое требование.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Обучить модель.
# n_estimators=100 — количество деревьев в лесу.
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Оценить.
# accuracy_score — доля правильных предсказаний.
preds = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, preds):.3f}")
