from app.models.analysis import Analysis

def test_analysis_model():
    a = Analysis(score_sector=80, score_index=70, score_final=75)
    assert a.score_final == 75
