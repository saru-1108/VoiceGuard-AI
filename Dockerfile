
# Use Python 3.12
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Prevent Python from creating cache files
ENV PYTHONDONTWRITEBYTECODE=1

# Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# Make project modules accessible
ENV PYTHONPATH=/app

# Copy dependency file
COPY requirements.txt .

# Install pinned dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Streamlit dashboard port
EXPOSE 8501

# Launch VoiceGuard AI dashboard
CMD ["streamlit", "run", "src/dashboard/app.py", "--server.address=0.0.0.0", "--server.port=8501"]
₹