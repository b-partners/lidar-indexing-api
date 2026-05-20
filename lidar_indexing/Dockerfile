FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    # Python
    python3 \
    python3-pip \
    python3-dev \
    build-essential \
    curl \
    tar \
    xz-utils \
    ca-certificates \
    # Image / raster libs
    libjpeg-turbo8 \
    libpng16-16 \
    libtiff5 \
    libwebp7 \
    libjbig0 \
    # GeoTIFF / projection
    libgeotiff5 \
    libproj22 \
    # Compression
    libzstd1 \
    zlib1g \
    # SQLite (needed by libproj/libcurl)
    libsqlite3-0 \
    # Network / TLS (OpenSSL 3)
    libssl3 \
    libcurl4 \
    libnghttp2-14 \
    libidn2-0 \
    libunistring2 \
    # Kerberos (pulled in by libcurl/libgssapi)
    libkrb5-3 \
    libk5crypto3 \
    libkrb5support0 \
    libgssapi-krb5-2 \
    libcom-err2 \
    libkeyutils1 \
    # SELinux / PCRE
    libselinux1 \
    libpcre2-8-0 \
    # C++ runtime
    libstdc++6 \
    libgcc-s1 \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m pip install --upgrade pip setuptools wheel

RUN pip3 install awslambdaric --no-cache-dir

WORKDIR /var/task

COPY lasindex.tar.xz /tmp/

RUN tar -xJvf /tmp/lasin