import pytest


@pytest.mark.api
def test_get_users_returns_user_list(reqres_client):
    """Verify that the public ReqRes users endpoint returns user data."""
    response = reqres_client.get_users(page=2)
    body = response.json()

    assert response.status_code == 200
    assert body["page"] == 2
    assert len(body["data"]) > 0
    assert {"id", "email", "first_name", "last_name", "avatar"} <= set(body["data"][0])
