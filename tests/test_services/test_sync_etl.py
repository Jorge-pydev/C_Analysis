import pandas as pd
import pytest


from scripts.etl_analysis import compute_final_score


def test_compute_final_score():
    df = pd.DataFrame([
        {"score_sector": 80, "score_index": 60},
        {"score_sector": 50, "score_index": None}
    ])

    result = compute_final_score(df)

    assert result.loc[0, "score_final"] == pytest.approx(0.6*80 + 0.4*60)
    assert result.loc[1, "score_final"] == 50
