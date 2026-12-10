FROM python:3.12-slim

RUN useradd --create-home appuser
WORKDIR /app

COPY worker.py .
USER appuser

CMD ["python", "worker.py"]