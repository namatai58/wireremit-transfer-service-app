FROM python:3.13-slim

WORKDIR /srv
RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app
ENV PATH="/srv/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

RUN useradd --no-create-home appuser
USER appuser

WORKDIR /srv
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

