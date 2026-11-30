import pytest

@pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
def test_get_user(api, base_url, user_id):

    response = api.get(
        f"{base_url}/users/{user_id}",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == user_id
    assert "name" in data
    assert "email" in data
