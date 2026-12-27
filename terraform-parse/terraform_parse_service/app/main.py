"""FastAPI entrypoint for the Terraform-Parse service."""

from fastapi import FastAPI, HTTPException

from app import generator
from app.generator import HCLValidationError
from app.schemas import GenerateResponse, PrivateS3BucketRequest, S3BucketRequest

app = FastAPI(title="Terraform-Parse", version="0.1.0")


def _validated(files: dict[str, str]) -> dict[str, str]:
    """Reject any file that is not valid Terraform HCL before returning."""
    for filename, hcl in files.items():
        try:
            generator.validate_hcl(filename, hcl)
        except HCLValidationError as exc:
            raise HTTPException(
                status_code=500,
                detail=f"Generated invalid Terraform: {exc}",
            ) from exc
    return files


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/resources/s3_bucket", response_model=GenerateResponse)
def generate_s3_bucket(req: S3BucketRequest) -> GenerateResponse:
    return GenerateResponse(files=_validated({
        "config.tf": generator.generate_config_hcl(req),
        f"{req.name}.tf": generator.generate_s3_bucket_hcl(req),
    }))


@app.post("/v1/component/private_s3_bucket", response_model=GenerateResponse)
def generate_private_s3_bucket(req: PrivateS3BucketRequest) -> GenerateResponse:
    return GenerateResponse(files=_validated({
        "config.tf": generator.generate_config_hcl(req),
        f"{req.name}.tf": generator.generate_private_s3_bucket_hcl(req),
    }))
