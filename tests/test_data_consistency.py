
def test_post_response_consistency(api, base_url):

    # Step 1: Data to create
    payload = {
        "title": "API Testing",
        "body": "Checking data consistency",
        "userId": 1
    }

    # Step 2: Create post
    post_response = api.post(
        f"{base_url}/posts",
        json=payload,
        timeout=10
    )

    assert post_response.status_code == 201

    created_data = post_response.json()

    # Step 3: Verify returned data
    assert created_data["title"] == payload["title"]
    assert created_data["body"] == payload["body"]
    assert created_data["userId"] == payload["userId"]

    # Step 4: Verify generated ID
    assert "id" in created_data
    assert isinstance(created_data["id"], int)
