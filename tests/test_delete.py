def test_delete_post(api, base_url):

    response = api.delete(
        f"{base_url}/posts/1",
        timeout=10
    )

    assert response.status_code == 200
