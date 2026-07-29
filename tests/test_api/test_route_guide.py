def test_get_guide_empty(client):
    response = client.get("/guide")
    assert response.status_code == 200
    assert response.json() == []
