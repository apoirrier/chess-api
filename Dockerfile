FROM python:alpine

RUN apk add --no-cache libstdc++

RUN pip install --upgrade pip

RUN adduser -D -u 1010 worker
USER worker
WORKDIR /home/worker

COPY --chown=worker:worker run.py .
COPY --chown=worker:worker pyproject.toml .
COPY --chown=worker:worker ./app app

RUN pip install --user "."
ENV PATH="/home/worker/.local/bin:${PATH}"

CMD ["python", "run.py"]
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request,sys; sys.exit(0) if urllib.request.urlopen('http://localhost:8000/health', timeout=2).status == 200 else sys.exit(1)"]