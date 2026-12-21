from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz():
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_s3_missing_required_field_is_rejected():
    # `bucket` is required -> request never reaches the generator.
    resp = client.post("/v1/resources/s3_bucket", json={"name": "assets"})
    assert resp.status_code == 422


def test_s3_generates_bucket():
    resp = client.post(
        "/v1/resources/s3_bucket",
        json={"name": "assets", "bucket": "tripla-static-assets"},
    )
    assert resp.status_code == 200

    body = resp.json()
    assert "files" in body
    # Expect one generated .tf file containing the bucket resource block.
    hcl = "\n".join(body["files"].values())
    assert 'resource "aws_s3_bucket" "assets"' in hcl
    assert "tripla-static-assets" in hcl
