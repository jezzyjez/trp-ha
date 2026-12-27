"""FastAPI entrypoint for the Terraform-Parse service."""

from fastapi import FastAPI

from app import generator
from app.schemas import GenerateResponse, PrivateS3BucketRequest, S3BucketRequest

app = FastAPI(title="Terraform-Parse", version="0.1.0")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/resources/s3_bucket", response_model=GenerateResponse)
def generate_s3_bucket(req: S3BucketRequest) -> GenerateResponse:
    return GenerateResponse(files={
        "config.tf": generator.generate_config_hcl(req),
        f"{req.name}.tf": generator.generate_s3_bucket_hcl(req),
    })


@app.post("/v1/component/private_s3_bucket", response_model=GenerateResponse)
def generate_private_s3_bucket(req: PrivateS3BucketRequest) -> GenerateResponse:
    return GenerateResponse(files={
        "config.tf": generator.generate_config_hcl(req),
        f"{req.name}.tf": generator.generate_private_s3_bucket_hcl(req),
    })
