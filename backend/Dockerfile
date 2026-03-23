# 🔥 Use optimized Python base
FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# 🔧 Install system dependencies (important for OpenCV + ML)
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

# 📦 Upgrade pip
RUN pip install --upgrade pip

# 📥 Copy requirements first (for caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 📂 Copy full project
COPY . .

# 📁 Create temp directory
RUN mkdir -p temp

# 🚀 Expose port
EXPOSE 8000

# ⚡ Start FastAPI
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]