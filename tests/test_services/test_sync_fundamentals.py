from app.models.company import Company
from scripts.sync_fundamentals import sync_fundamentals


def test_sync_fundamentals(db_session):
    company = Company(symbol="AAA", name="AAA Corp")
    db_session.add(company)
    db_session.commit()

    data = {"AAA": {"pe_ratio": 10.5, "roe": 0.2}}

    sync_fundamentals(db_session, data)

    fundamentals = company.fundamentals
    assert fundamentals.pe_ratio == 10.5

