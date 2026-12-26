FROM ubuntu:26.04

ENV DEBIAN_FRONTEND=nonineractive \
		PYTHONUNBUFFERED=1 \
		PYTHONDONTWRITEBYTECODE=1 \
		POETRY_VERSION=2.2.0 \
		POETRY_HOME="/opt/poetry" \
		POETRY_VIRTUALENVS_CREATE=false \
		POETRY_NO_INTERACTION=1

RUN apt-get update && apt-get install -y --no-install-recommends \
		python3 python3-venv python3-dev python3-pip python3-ipykernel build-essential \
		curl \
		git \
		&& rm -rf /var/lib/apt/lists/*

RUN ln -sf /usr/bin/python3 /usr/bin/python \
		&& ln -sf /usr/bin/pip3 /usr/bin/pip \
		&& rm -rf /usr/lib/python3.*/EXTERNALLY-MANAGED 

RUN curl -sSL https://install.python-poetry.org | python3 - \
		&& ln -s /opt/poetry/bin/poetry /usr/local/bin/poetry

WORKDIR /workspace
