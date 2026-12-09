FROM zeek/zeek:8.0.10

USER root

RUN apt-get update \
    && apt-get install -y --no-install-recommends tcpdump \
    && rm -rf /var/lib/apt/lists/*

COPY local.zeek /usr/local/share/zeek/site/local.zeek

RUN mkdir -p /logs
VOLUME ["/logs"]

WORKDIR /logs

CMD ["zeek", "-C", "-i", "eth0", "local"]
