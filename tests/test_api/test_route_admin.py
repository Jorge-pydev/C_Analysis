def test_get_admin_empty(client):
    response = client.get("/admin")
    assert response.status_code == 200
    assert response.json() == []
