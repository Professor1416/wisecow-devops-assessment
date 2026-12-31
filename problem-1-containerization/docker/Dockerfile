FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        bash \
        ca-certificates \
        cowsay \
        fortune-mod \
        fortunes-min \
        netcat-openbsd && \
    rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

RUN groupadd --system --gid 10001 wisecow && \
    useradd --system \
        --uid 10001 \
        --gid wisecow \
        --no-create-home \
        --home-dir /nonexistent \
        --shell /usr/sbin/nologin \
        wisecow

WORKDIR /opt/wisecow

COPY --chown=wisecow:wisecow app/wisecow.sh ./wisecow.sh

RUN chmod 0555 ./wisecow.sh

USER wisecow

EXPOSE 4499

CMD ["/usr/bin/bash", "/opt/wisecow/wisecow.sh"]
