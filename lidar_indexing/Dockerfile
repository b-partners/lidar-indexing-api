FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    build-essential \
    curl \
    tar \
    xz-utils \
    libjpeg62 \
    libpng16-16 \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m pip install --upgrade pip setuptools wheel

RUN pip3 install awslambdaric --no-cache-dir

WORKDIR /var/task

COPY lasindex.tar.xz /tmp/

RUN tar -xJvf /tmp/lasindex.tar.xz -C /opt/ && \
    chmod +x /opt/lasindex/lasindex64

ENV LD_LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH}"
ENV PATH="/opt/lasindex:${PATH}"

COPY app.py requirements.txt ./

RUN pip3 install -r requirements.txt -t . --no-cache-dir

ENTRYPOINT ["python3", "-m", "awslambdaric"]
CMD ["app.lambda_handler"]