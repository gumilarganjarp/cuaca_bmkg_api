FROM python:3.10 AS base
FROM base AS dependency

COPY requirements.txt /
WORKDIR /
RUN pip install -r requirements.txt \
    && cp /usr/share/zoneinfo/Asia/Jakarta /etc/localtime \
    && echo "Asia/Jakarta" > /etc/timezone


FROM dependency
COPY ./ /app
WORKDIR /app
ENTRYPOINT ["python", "api.py"]