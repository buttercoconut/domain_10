# This is a minimal Dockerfile for the backend
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "package_tour_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
