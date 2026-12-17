FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY *.py .

ENV APP_MODE=server

USER nobody
EXPOSE 5000

STOPSIGNAL SIGINT
CMD ["python", "app.py"]
