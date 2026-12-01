FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml setup.cfg requirements.txt README.md ./
COPY src/ ./src/

RUN python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip install --no-cache-dir .

ENTRYPOINT ["three_r_project"]
