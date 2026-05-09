import pytest


@pytest.mark.api
def test_post_login_returns_token(reqres_client):
    """Verify successful login response from the ReqRes demo API."""
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "pistol",
    }

    response = reqres_client.login(payload)
    body = response.json()

    assert response.status_code == 200
    assert "token" in body
    assert body["token"]
