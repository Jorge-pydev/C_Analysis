import json
from app.models.index import Index
from app.services.sync_service import sync_index_from_json

def test_sync_index(db_session, tmp_path):
    index = Index(name="Test Index", symbol="TEST")
    db_session.add(index)
    db_session.commit()

    json_file = tmp_path / "companies.json"
    json_file.write_text(json.dumps([
        {"symbol": "AAA", "name": "AAA Corp", "sector": "Tech", "industry": "Software"}
    ]))

    sync_index_from_json("Test Index", str(json_file))

    company = db_session.query(Index).filter_by(name="Test Index").first()
    assert company is not None
