from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz():
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_s3_missing_required_field_is_rejected():
    resp = client.post("/v1/resources/s3_bucket", json={"name": "assets"})
    assert resp.status_code == 422


def test_s3_always_returns_config_with_provider():
    resp = client.post(
        "/v1/resources/s3_bucket",
        json={"name": "assets", "bucket_name": "tripla-bucket", "aws_region": "eu-west-1"},
    )
    assert resp.status_code == 200

    files = resp.json()["files"]
    assert "config.tf" in files
    assert 'provider "aws"' in files["config.tf"]
    assert 'region = "eu-west-1"' in files["config.tf"]


def test_s3_generates_bucket():
    resp = client.post(
        "/v1/resources/s3_bucket",
        json={"name": "assets", "bucket_name": "tripla-static-assets"},
    )
    assert resp.status_code == 200

    body = resp.json()
    assert "files" in body
    hcl = "\n".join(body["files"].values())
    assert 'resource "aws_s3_bucket" "assets"' in hcl
    assert "tripla-static-assets" in hcl


def test_s3_rejects_unknown_field():
    resp = client.post(
        "/v1/resources/s3_bucket",
        json={"name": "assets", "bucket_name": "tripla-bucket", "aws_regon": "eu-west-1"},
    )
    assert resp.status_code == 422
