FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./

RUN python -m pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

COPY . /app

CMD ["/bin/sh", "-c", "python auto_test.py"]
