# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy dependency file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy model and inference script
COPY model.pkl .
COPY inference.py .

# Create input/output directories
RUN mkdir -p /input/logs /output

# Run inference script
CMD ["python", "inference.py"]
