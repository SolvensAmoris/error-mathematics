FROM python:3.11.11-slim@sha256:081075da77b2b55c23c088251026fb69a7b2bf92471e491ff5fd75c192fd38e5
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /work
COPY REPLICATION-001/environment.lock /work/environment.lock
RUN python -m pip install --no-cache-dir --requirement /work/environment.lock
COPY miod_synthetic.py pilot_summary.json test_miod_synthetic.py /work/
COPY REPLICATION-001/ /work/replication/
WORKDIR /work/replication
ENTRYPOINT ["sh", "./run.sh"]
