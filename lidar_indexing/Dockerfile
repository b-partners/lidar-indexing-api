FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    software-properties-common \
    python3.12 python3.12-dev python3-pip \
    tar gzip \
    && add-apt-repository ppa:ubuntugis/ubuntugis-unstable \
    && apt-get update && apt-get install -y \
    pdal \
    && apt-get clean

RUN pip3 install awslambdaric --break-system-packages

WORKDIR /var/task
COPY app.py requirements.txt ./
RUN pip3 install -r requirements.txt -t . --break-system-packages

ENTRYPOINT ["/usr/bin/python3.12", "-m", "awslambdaric"]
CMD ["app.lambda_handler"]