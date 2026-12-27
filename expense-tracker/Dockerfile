# 1. Start small
FROM python:3.13-slim

# 2. Work in one folder
WORKDIR /app

# 3. Install packages first, so rebuilds are fast
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Then copy our code
COPY . .

# 5. Don't run as admin
RUN useradd --create-home appuser \
    && mkdir /data \
    && chown appuser /data
USER appuser
ENV DB_PATH=/data/expenses.db

# 6. Let Docker check that the app is healthy
HEALTHCHECK CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://localhost:8000/health')"]

# 7. Start a real web server
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
