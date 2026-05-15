# Use official Python runtime
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    netcat-openbsd \
    net-tools \
    iputils-ping \
    curl \
    --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary files
RUN touch attack_logs.json authorized_users.json proxies.txt

# Expose port for health checks
EXPOSE 8080

# Run the bot
CMD ["python", "main.py"]