FROM python:3.12-slim

# Application directory
WORKDIR /app

# Install dependencies first
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY app.py .

# Flask application port
EXPOSE 5000

# Run production WSGI server
CMD ["gunicorn", \
    "--bind", "0.0.0.0:5000", \
    "--workers", "2", \
    "--access-logfile", "-", \
    "--error-logfile", "-", \
    "app:app"]