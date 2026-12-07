FROM python:alpine

RUN apk add --no-cache libstdc++

RUN pip install --upgrade pip

RUN adduser -D -u 1010 worker
USER worker
WORKDIR /home/worker

COPY --chown=worker:worker run.py .
COPY --chown=worker:worker requirements.txt .

RUN pip install --user -r requirements.txt
ENV PATH="/home/worker/.local/bin:${PATH}"

COPY --chown=worker:worker ./app app

RUN ruff check .
RUN ruff format .
RUN pyright

CMD ["python", "run.py"]
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request,sys; sys.exit(0) ifurllib.request.urlopen('http://localhost:8000/health', timeout=2).status == 200 else sys.exit(1)"]