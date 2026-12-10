FROM python:3.11.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /work
COPY REPLICATION-001/environment.lock /work/environment.lock
RUN python -m pip install --no-cache-dir --requirement /work/environment.lock
COPY miod_synthetic.py pilot_summary.json test_miod_synthetic.py /work/
COPY REPLICATION-001/ /work/replication/
WORKDIR /work/replication
ENTRYPOINT ["sh", "./run.sh"]
