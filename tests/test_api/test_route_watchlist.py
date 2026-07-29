def test_get_watchlist_empty(client):
    response = client.get("/watchlist")
    assert response.status_code == 200
    assert response.json() == []
