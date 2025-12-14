FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY apps/smtp/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY apps/smtp/src ./src

# Create storage directory
RUN mkdir -p /app/storage/attachments

# Run the server
CMD ["python", "-m", "src.server"]
