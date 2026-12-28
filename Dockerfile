# Dockerfile FROM — базовый образ. python:3.11-slim = Python 3.11 без лишних пакетов.
#FROM python:3.12-slim
# WORKDIR — рабочая папка внутри контейнера. Все следующие команды выполняются относительно неё.
#WORKDIR /app
# COPY — копирует файл из вашей локальной папки в контейнер. Сначала копируем только requirements.txt — это кэшируется, чтобы при изменении кода не переустанавливать зависимости заново.
#COPY requirements.txt .
# RUN — выполняет команду при сборке образа. Устанавливает Python-зависимости.
#RUN pip install --no-cache-dir -r requirements.txt
# Копируем код.
#COPY train.py .
# CMD — команда, которая запускается при старте контейнера.
#CMD ["python", "train.py"]



# Dockerfile
FROM python:3.12-slim
WORKDIR /app

# Копируем requirements.txt (в нём теперь есть fastapi и uvicorn)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем app.py вместо train.py
COPY app.py .

# Запускаем uvicorn, а не python train.py.
# Это делает контейнер HTTP-сервисом.
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
