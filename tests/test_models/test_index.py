from app.models.index import Index

def test_index_model():
    idx = Index(name="Dow Jones", symbol="^DJI")
    assert idx.name == "Dow Jones"
    assert idx.symbol == "^DJI"
