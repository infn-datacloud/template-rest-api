ARG PYTHON_VERSION=3.12
ARG POETRY_VERSION=2.1

FROM harbor.cloud.infn.it/datacloud-middleware/poetry:${POETRY_VERSION}-python${PYTHON_VERSION}

WORKDIR /app

# Copy and install files as root user
COPY ./pyproject.toml ./poetry.lock ./README.md /app/
# Copy the application code (needed to install the application)
COPY ./app /app/app

RUN poetry install

# Set user as non-root user
USER ${USERNAME}

CMD ["fastapi", "run", "/app/app/main.py", "--port", "80"]