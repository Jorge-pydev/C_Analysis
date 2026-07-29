def test_get_analysis_empty(client):
    response = client.get("/analysis")
    assert response.status_code == 200
    assert response.json() == []
