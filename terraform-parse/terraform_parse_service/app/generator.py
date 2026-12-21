"""Terraform HCL generation logic."""

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from pydantic import BaseModel

from app.schemas import S3BucketRequest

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


class S3BucketGenerator(BaseGenerator):
    template_name = "s3_bucket.tf.j2"

def generate_s3_bucket_hcl(req: S3BucketRequest) -> str:
    """Translate an S3 request into an aws_s3_bucket HCL block."""
    return S3BucketGenerator().render(req)
