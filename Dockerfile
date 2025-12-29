FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY pfsense_monitor.py .
COPY setup.py .

# Create logs directory
RUN mkdir -p logs

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash monitor
RUN chown -R monitor:monitor /app
USER monitor

# Health check endpoint (optional - for future web interface)
EXPOSE 8080

# Default command
CMD ["python3", "pfsense_monitor.py"]