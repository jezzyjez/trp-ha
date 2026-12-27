import pytest

from app import generator
from app.generator import HCLValidationError

VALID_HCL = 'resource "aws_s3_bucket" "a" {\n  bucket = "x"\n}\n'
MALFORMED_HCL = 'resource "aws_s3_bucket" "a" {\n  bucket = "x"\n'  # missing closing brace


def test_validate_hcl_accepts_valid_terraform():
    generator.validate_hcl("ok.tf", VALID_HCL)


def test_validate_hcl_rejects_malformed_terraform():
    with pytest.raises(HCLValidationError):
        generator.validate_hcl("bad.tf", MALFORMED_HCL)
