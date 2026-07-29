from app.models.company import Company

def test_company_model():
    c = Company(
        symbol="AAPL",
        name="Apple Inc",
        sector="Technology",
        industry="Consumer Electronics"
    )
    assert c.symbol == "AAPL"
    assert c.name == "Apple Inc"
