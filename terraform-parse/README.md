## Terraform-Parse Service Build, Test & Run

The service lives in [`terraform_parse_service/`](terraform_parse_service/). It is a
FastAPI app that renders an API request into Terraform HCL. Dependencies are managed using `uv`

### Prerequisites
- Python 3.11+
- uv
- Docker (optional — only for the container build)

### Install & run locally
```bash
cd terraform_parse_service
uv sync                                 # install deps from uv.lock
uv run uvicorn app.main:app --reload    # http://127.0.0.1:8000
```

### Test
```bash
cd terraform_parse_service
uv run pytest -q
```

### Build & run with Docker
```bash
cd terraform_parse_service
docker build -t terraform-parse-service:dev .
docker run --rm -p 8000:8000 terraform-parse-service:dev
```

### Using the API
Interactive docs (Swagger UI): http://127.0.0.1:8000/docs

Health check:
```bash
curl -s localhost:8000/healthz          # {"status":"ok"}
```

Generate an S3 bucket `.tf` (pipe through `jq -r` to unescape the HCL):
```bash
curl -s -X POST localhost:8000/v1/resources/s3_bucket \
  -H 'Content-Type: application/json' \
  -d '{"name":"assets","bucket_name":"tripla-bucket","acl":"private"}' \
| jq -r '.files["assets.tf"]'
```

Request fields:

| field | type | required | default | notes |
|---|---|---|---|---|
| `name` | string | yes | — | Terraform local resource name; also the output filename |
| `bucket_name` | string | yes | — | S3 bucket name |
| `acl` | string | no | `null` | e.g. `private` |
| `versioning` | bool | no | `false` | enable bucket versioning |
| `tags` | object | no | `null` | key/value tags |

Response envelope:
```json
{
  "files": { "assets.tf": "resource \"aws_s3_bucket\" \"assets\" { ... }" },
}
```
