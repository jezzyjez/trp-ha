# Terraform-Parse Service

API service that generates Terraform HCL from a structured JSON payload.

## Layout

```
terraform_parse_service/
├── app/
│   ├── __init__.py
│   ├── main.py       # FastAPI app + routes
│   ├── schemas.py    # pydantic request/response models
│   └── generator.py  # HCL generation logic
├── tests/
└── pyproject.toml
```

## Setup

```bash
uv sync
```

## Run

```bash
uv run uvicorn app.main:app --reload
```
