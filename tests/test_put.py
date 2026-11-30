def test_update_post(api, base_url):

    payload = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Content",
        "userId": 1
    }

    response = api.put(
        f"{base_url}/posts/1",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Updated Title"
    assert data["body"] == "Updated Content"
    assert data["userId"] == 1
