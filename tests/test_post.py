def test_create_post(api, base_url):

    payload = {
        "title": "Learning API Testing",
        "body": "Testing POST request using Python",
        "userId": 1
    }

    response = api.post(
        f"{base_url}/posts",
        json=payload,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data
