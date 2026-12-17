FROM python:3.11.18-slim
WORKDIR /app

COPY flaskr/requirements.txt requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY flaskr/ /app/flaskr/

EXPOSE 5000

CMD ["flask", "--app", "flaskr", "run", "--host=0.0.0.0", "--port=5000"]