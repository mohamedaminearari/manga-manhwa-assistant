# 1. Base image
FROM python:3.13

# 2. Prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Working directory inside container
WORKDIR /app

# 4. Install system dependencies (optional but safe)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 5. Copy requirements first (Docker cache optimization)
COPY requirements.txt .

# 6. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7. Copy application code
COPY app.py .

# 8. Expose backend port (change if needed)
EXPOSE 8000

# 9. Start the backend
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]