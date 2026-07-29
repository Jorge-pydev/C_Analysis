from app.models.fundamentals import Fundamentals

def test_fundamentals_model():
    f = Fundamentals(
        pe_ratio=15.2,
        roe=0.25,
        debt_to_equity=0.5
    )
    assert f.pe_ratio == 15.2
    assert f.roe == 0.25
