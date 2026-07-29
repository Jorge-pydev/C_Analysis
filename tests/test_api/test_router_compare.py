def test_get_compare_empty(client):
    response = client.get("/compare")
    assert response.status_code == 200
    assert response.json() == []
