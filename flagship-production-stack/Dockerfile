FROM python:3.12-alpine
RUN apk update && apk upgrade --no-cache
WORKDIR /app
COPY app.py .
EXPOSE 8000
CMD ["python3", "app.py"]
