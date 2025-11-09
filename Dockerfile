FROM python:3.10-alpine AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml poetry.lock /app/

RUN pip install --no-cache-dir poetry \
    && apk add --no-cache gettext

RUN poetry config virtualenvs.create false \
    && poetry install --without dev --no-interaction --no-ansi --no-root

RUN find /usr/local/lib/python3.10/site-packages \
    -type d \( \
        -name "_distutils_hack" -o \
        -name "build*" -o \
        -name "cachecontrol*" -o \
        -name "cleo*" -o \
        -name "crashtest*" -o \
        -name "distlib*" -o \
        -name "dulwich*" -o \
        -name "exceptiongroup*" -o \
        -name "fastjsonschema*" -o \
        -name "filelock*" -o \
        -name "findpython*" -o \
        -name "importlib_metadata*" -o \
        -name "installer*" -o \
        -name "jaraco*" -o \
        -name "jeepney*" -o \
        -name "keyring*" -o \
        -name "more_itertools*" -o \
        -name "pbs_installer*" -o \
        -name "pkg_resources" -o \
        -name "pkginfo*" -o \
        -name "platformdirs*" -o \
        -name "pip*" -o \
        -name "poetry*" -o \
        -name "pyproject_hooks*" -o \
        -name "secretstorage*" -o \
        -name "setuptools*" -o \
        -name "shellingham*" -o \
        -name "tomli*" -o \
        -name "tomlkit*" -o \
        -name "trove_classifiers*" -o \
        -name "virtualenv*" -o \
        -name "wheel*" -o \
        -name "zipp*" -o \
        -name "zstandard*" \
    \) -exec rm -rf {} + \
    && rm -rf /usr/local/lib/python3.10/site-packages/__pycache__

RUN find /usr/local/bin \
    -type f \( \
        -name "2to3*" -o \
        -name "idle*" -o \
        -name "keyring" -o \
        -name "findpython" -o \
        -name "dul*" -o \
        -name "pbs-install" -o \
        -name "pkginfo" -o \
        -name "poetry" -o \
        -name "pyproject-build" -o \
        -name "trove-classifiers" -o \
        -name "virtualenv" -o \
        -name "wheel" -o \
        -name "normalizer" -o \
        -name "pip*" -o \
        -name "pydoc*" -o \
        -name "python*-config" \
        -name "httpx" -o \
        -name "markdown_py" -o \
    \) -exec rm -f {} \;


FROM python:3.10-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apk add --no-cache \
    gettext

COPY --from=builder /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

COPY . /app