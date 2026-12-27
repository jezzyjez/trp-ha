from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_private_s3_missing_required_field_is_rejected():
    resp = client.post("/v1/component/private_s3_bucket", json={"name": "assets"})
    assert resp.status_code == 422


def test_private_s3_generates_hardened_bucket():
    resp = client.post(
        "/v1/component/private_s3_bucket",
        json={"name": "assets", "bucket_name": "tripla-bucket"},
    )
    assert resp.status_code == 200

    hcl = "\n".join(resp.json()["files"].values())
    assert 'resource "aws_s3_bucket" "assets"' in hcl
    assert 'resource "aws_s3_bucket_public_access_block" "assets"' in hcl
    assert 'resource "aws_s3_bucket_acl" "assets"' in hcl
    assert 'acl    = "private"' in hcl
    assert "block_public_acls       = true" in hcl
    assert 'resource "aws_s3_bucket_server_side_encryption_configuration" "assets"' in hcl
