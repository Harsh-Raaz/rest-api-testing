def test_invalid_endpoint(api, base_url):

    response = api.get(
        f"{base_url}/invalid-endpoint",
        timeout=10
    )

    assert response.status_code == 404


def test_invalid_user(api, base_url):

    response = api.get(
        f"{base_url}/users/999999",
        timeout=10
    )

    assert response.status_code == 404
