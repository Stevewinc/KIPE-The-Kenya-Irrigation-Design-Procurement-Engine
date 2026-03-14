FROM python:3.10-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ .
COPY database/schema.sql /docker-entrypoint-initdb.d/
ENV FLASK_APP=app.py
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]