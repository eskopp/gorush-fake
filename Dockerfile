FROM python:3.14-alpine

ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY server.py .
USER nobody

EXPOSE 8088
HEALTHCHECK --interval=10s --timeout=3s CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://127.0.0.1:{os.environ.get(\"PORT\", \"8088\")}/healthz')"

CMD ["python", "server.py"]
