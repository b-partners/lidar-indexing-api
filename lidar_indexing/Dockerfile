FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    build-essential \
    curl \
    tar \
    xz-utils \
    ca-certificates \
    libjpeg-turbo8 \
    libpng16-16 \
    libtiff6 \
    libwebp7 \
    libjbig0 \
    libgeotiff5 \
    libproj25 \
    libzstd1 \
    zlib1g \
    libsqlite3-0 \
    libssl3 \
    libcurl4t64 \
    libnghttp2-14 \
    libidn2-0 \
    libunistring5 \
    libkrb5-3 \
    libk5crypto3 \
    libkrb5support0 \
    libgssapi-krb5-2 \
    libcom-err2 \
    libkeyutils1 \
    libselinux1 \
    libpcre2-8-0 \
    libstdc++6 \
    libgcc-s1 \
    && rm -rf /var/lib/apt/lists/*

RUN ln -sf /usr/lib/x86_64-linux-gnu/libjpeg.so.8 \
           /usr/lib/x86_64-linux-gnu/libjpeg.so.62

RUN pip3 install awslambdaric --no-cache-dir --break-system-packages

COPY lasindex.tar.xz /tmp/lasindex.tar.xz

RUN tar -xJf /tmp/lasindex.tar.xz -C /opt/ && \
    chmod +x /opt/lasindex/lasindex64 && \
    rm /tmp/lasindex.tar.xz

RUN ldd /opt/lasindex/lasindex64 | grep "not found" && echo "LIBS MANQUANTES" || echo "Toutes les libs sont OK"

ENV LD_LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH}"
ENV PATH="/opt/lasindex:${PATH}"

WORKDIR /var/task

COPY app.py requirements.txt ./

RUN pip3 install -r requirements.txt -t . --no-cache-dir --break-system-packages

ENTRYPOINT ["python3", "-m", "awslambdaric"]
CMD ["app.lambda_handler"]