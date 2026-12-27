"""Terraform HCL generation logic."""

from pathlib import Path

import hcl2
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from pydantic import BaseModel

from app.schemas import S3BucketRequest, PrivateS3BucketRequest


class HCLValidationError(Exception):
    """Raised when generated HCL fails to parse as valid Terraform syntax."""


def validate_hcl(filename: str, hcl: str) -> None:
    """Validate the generated hcl file using python-hcl2. The validation is syntax level only."""
    try:
        hcl2.loads(hcl)
    except Exception as exc:
        raise HCLValidationError(f"{filename}: {exc}") from exc

TEMPLATE_DIR = Path(__file__).parent / "terraform_templates"

_env = Environment(
    loader=FileSystemLoader(TEMPLATE_DIR),
    undefined=StrictUndefined,
    keep_trailing_newline=True,
    autoescape=False,
)

def render_template(template_name: str, context: dict) -> str:
    """Render a Terraform template to an HCL string."""
    return _env.get_template(template_name).render(**context)


class BaseGenerator:
    """Base for resource generators. Subclasses set `template_name`"""
    template_name: str

    def render(self, req: BaseModel) -> str:
        return render_template(self.template_name, req.model_dump())


class ConfigGenerator(BaseGenerator):
    template_name = "config.tf.j2"


class S3BucketGenerator(BaseGenerator):
    template_name = "s3_bucket.tf.j2"


class PrivateS3BucketGenerator(BaseGenerator):
    template_name = "private_s3_bucket.tf.j2"


def generate_config_hcl(req: BaseModel) -> str:
    """Render the terraform{} + provider block (config.tf)."""
    return ConfigGenerator().render(req)


def generate_s3_bucket_hcl(req: S3BucketRequest) -> str:
    """Translate an S3 request into an aws_s3_bucket HCL block."""
    return S3BucketGenerator().render(req)


def generate_private_s3_bucket_hcl(req: PrivateS3BucketRequest) -> str:
    """Translate a request into a hardened (private) aws_s3_bucket + controls."""
    return PrivateS3BucketGenerator().render(req)
