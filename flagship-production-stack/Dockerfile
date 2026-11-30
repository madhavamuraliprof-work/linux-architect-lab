FROM python:3.12-alpine
RUN apk update && apk upgrade --no-cache && pip install --no-cache-dir psycopg2-binary
WORKDIR /app
COPY app.py .
EXPOSE 8000
CMD ["python3", "app.py"]
