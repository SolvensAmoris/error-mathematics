FROM python:3.11.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /work
COPY environment.lock /work/environment.lock
RUN python -m pip install --no-cache-dir --requirement /work/environment.lock
COPY . /work/replication
WORKDIR /work/replication
ENTRYPOINT ["sh", "./run.sh"]
