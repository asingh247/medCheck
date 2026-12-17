FROM python:3.11.18-slim
WORKDIR /app

COPY flaskr/requirements.txt requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt