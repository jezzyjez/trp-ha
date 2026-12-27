"""Request/response schemas for the Terraform-Parse API."""

from pydantic import BaseModel, Field


class S3BucketRequest(BaseModel):
    """Input for generating an aws_s3_bucket resource."""

    name: str = Field(..., description="Local Terraform resource name")
    bucket_name: str = Field(..., description="S3 bucket name")
    aws_region: str = Field(default="ap-northeast-1", description="AWS region for the provider")
    acl: str | None = Field(default=None, description="Canned ACL, e.g. private")
    versioning: bool = Field(default=False, description="Enable bucket versioning")
    tags: dict[str, str] | None = Field(default=None, description="Resource tags")


class GenerateResponse(BaseModel):
    """Generic response for endpoints."""

    files: dict[str, str] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
    metadata: dict[str, object] = Field(default_factory=dict)

class PrivateS3BucketRequest(BaseModel):
    """Input for a hardened (private) S3 bucket: public access blocked,
    ACL private, and encryption at rest."""

    name: str = Field(..., description="Local Terraform resource name")
    bucket_name: str = Field(..., description="S3 bucket name")
    aws_region: str = Field(default="ap-northeast-1", description="AWS region for the provider")
    versioning: bool = Field(default=False, description="Enable bucket versioning")
    encryption: bool = Field(default=True, description="Enable encryption at rest (SSE-S3)")
    tags: dict[str, str] | None = Field(default=None, description="Resource tags")
