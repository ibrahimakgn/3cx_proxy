FROM python:3.11-slim

WORKDIR /app

# Dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# App
COPY src/ ./src/

# Environment
ENV PORT=8080
ENV HOST=0.0.0.0

EXPOSE 8080

CMD ["python", "src/main.py"]
