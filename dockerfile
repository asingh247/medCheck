FROM python:3.11.18-slim as base
WORKDIR /app

COPY flaskr/requirements.txt requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

FROM base AS development

CMD ["flask", "--app", "flaskr", "run", "--host=0.0.0.0", "--port=5000"]

# Production stage
FROM base AS production

RUN python -m pip install --no-cache-dir gunicorn

COPY artifacts/ ./artifacts/
COPY flaskr/ ./flaskr/

CMD ["gunicorn", "--workers", "1", "--bind", "0.0.0.0:5000", "flaskr:create_app()"]