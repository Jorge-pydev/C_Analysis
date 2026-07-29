def test_get_companies_empty(client):
    response = client.get("/companies")
    assert response.status_code == 200
    assert response.json() == []
