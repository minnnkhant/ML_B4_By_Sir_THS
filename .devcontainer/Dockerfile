FROM python:3.14.10-slim-trixie

ENV PYTHONUNBUFFERED=1 \
		PYTHONDONTWRITEBYTECODE=1 \
		POETRY_VERSION=2.2.0 \
		POETRY_HOME="/opt/poetry" \
		POETRY_VIRTUALENVS_CREATE=false \
		POETRY_NO_INTERACTION=1

RUN apt-get update && apt-get install -y --no-install-recommends \
		curl \
		git \
		&& rm -rf /var/lib/apt/lists/*

RUN curl -sSL https://install.python-poetry.org | python3 - \
		&& ln -s /opt/poetry/bin/poetry /usr/local/bin/poetry

WORKDIR /workspace
