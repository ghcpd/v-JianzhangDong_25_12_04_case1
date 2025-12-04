FROM python:3.11-slim

WORKDIR /app

# Install build tools (if any libraries require compilation) and pip upgrade
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    libxml2-dev \
    libxslt1-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN python -m pip install --upgrade pip setuptools wheel
RUN python -m pip install --no-cache-dir -r requirements.txt

# copy source and tests
COPY . .

CMD ["/bin/bash", "./run_test.sh"]
