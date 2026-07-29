import numpy as np
import pandas as pd

from app.database.connection import engine, SessionLocal
from app.models.analysis import Analysis



# Cargar fundamentals + companies + índices

def load_raw_data() -> pd.DataFrame:
    query = """
        SELECT
            f.id AS fundamentals_id,
            f.pe_ratio,
            f.pb_ratio,
            f.ps_ratio,
            f.roe,
            f.roa,
            f.profit_margin,
            f.operating_margin,
            f.gross_margin,
            f.ebitda_margin,
            f.quick_ratio,
            f.current_ratio,
            f.debt_to_equity,

            c.id AS company_id,
            c.symbol,
            c.sector,
            c.industry,

            ic.index_id,
            i.name AS index_name
        FROM fundamentals f
        JOIN companies c ON c.id = f.company_id
        LEFT JOIN index_companies ic ON ic.company_id = c.id
        LEFT JOIN indices i ON i.id = ic.index_id
    """

    df_raw = pd.read_sql(query, engine)
    return df_raw



# Seleccionar índice principal por empresa

def select_primary_index(df_raw: pd.DataFrame) -> pd.DataFrame:
    df_sorted = df_raw.sort_values(["company_id", "index_id"])
    df_primary = df_sorted.drop_duplicates(subset=["company_id"], keep="first")
    return df_primary



# Percentiles sectoriales

def percentile_rank(series):
    return series.rank(pct=True) * 100


SECTOR_METRICS = [
    "pe_ratio", "pb_ratio", "ps_ratio",
    "roe", "roa", "profit_margin",
    "operating_margin", "gross_margin", "ebitda_margin",
    "quick_ratio", "current_ratio", "debt_to_equity"
]


def compute_sector_scores(df):
    df2 = df.copy()

    metrics_higher = [
        "roe", "roa", "profit_margin", "operating_margin",
        "gross_margin", "ebitda_margin", "quick_ratio", "current_ratio"
    ]

    metrics_lower = ["pe_ratio", "pb_ratio", "ps_ratio", "debt_to_equity"]

    # Percentiles por sector
    for col in metrics_higher:
        df2[f"sector_score_{col}"] = df2.groupby("sector")[col].transform(percentile_rank)

    for col in metrics_lower:
        df2[f"sector_score_{col}"] = 100 - df2.groupby("sector")[col].transform(percentile_rank)

    # Score sectorial = promedio de percentiles disponibles
    score_cols = [c for c in df2.columns if c.startswith("sector_score_")]
    df2["score_sector"] = df2[score_cols].mean(axis=1)

    return df2



# Percentiles indexados

def compute_index_scores(df):
    df2 = df.copy()

    metrics_higher = [
        "roe", "roa", "profit_margin", "operating_margin",
        "gross_margin", "ebitda_margin", "quick_ratio", "current_ratio"
    ]

    metrics_lower = ["pe_ratio", "pb_ratio", "ps_ratio", "debt_to_equity"]

    # Si ninguna empresa tiene índice (none)
    if df2["index_id"].isna().all():
        df2["score_index"] = None
        return df2

    for col in metrics_higher:
        df2[f"index_score_{col}"] = df2.groupby("index_id")[col].transform(percentile_rank)

    for col in metrics_lower:
        df2[f"index_score_{col}"] = 100 - df2.groupby("index_id")[col].transform(percentile_rank)

    score_cols = [c for c in df2.columns if c.startswith("index_score_")]
    df2["score_index"] = df2[score_cols].mean(axis=1)

    return df2



# Score final

def compute_final_score(df):
    df2 = df.copy()

    def combine(row):
        if pd.isna(row["score_index"]):
            return row["score_sector"]
        return 0.6 * row["score_sector"] + 0.4 * row["score_index"]

    df2["score_final"] = df2.apply(combine, axis=1)
    return df2



# Insert/update en tabla analysis

def upsert_analysis(df_final):
    session = SessionLocal()
    try:
        for _, row in df_final.iterrows():
            company_id = int(row["company_id"])

            analysis = session.query(Analysis).filter_by(company_id=company_id).first()
            if analysis is None:
                analysis = Analysis(company_id=company_id)

            # Scores
            analysis.score_sector = row["score_sector"]
            analysis.score_index = row["score_index"]
            analysis.score_final = row["score_final"]

            # Sector metrics
            for m in SECTOR_METRICS:
                setattr(analysis, f"sector_{m}", row.get(f"sector_{m}"))

            # Index metrics
            for m in SECTOR_METRICS:
                setattr(analysis, f"index_{m}", row.get(f"index_{m}"))

            session.add(analysis)

        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def compute_sector_averages(df: pd.DataFrame) -> pd.DataFrame:
    df2 = df.copy()

    sector_stats = (
        df2.groupby("sector")[SECTOR_METRICS]
        .mean()
        .add_prefix("sector_")
    )

    df_with_sector = df2.merge(
        sector_stats,
        left_on="sector",
        right_index=True,
        how="left",
    )

    return df_with_sector

def compute_index_averages(df: pd.DataFrame) -> pd.DataFrame:
    df2 = df.copy()

    if df2["index_id"].isna().all():
        # No hay índices: rellenamos columnas index a None
        for m in SECTOR_METRICS:
            df2[f"index_{m}"] = None
        return df2

    index_stats = (
        df2.groupby("index_id")[SECTOR_METRICS]
        .mean()
        .add_prefix("index_")
    )

    df_with_index = df2.merge(
        index_stats,
        left_on="index_id",
        right_index=True,
        how="left",
    )

    return df_with_index


#  ETL Principal

def main():
    print("1. Cargando datos crudos...")
    df_raw = load_raw_data()

    print("2. Seleccionando índice principal por empresa...")
    df_primary = select_primary_index(df_raw)

    print("3. Calculando percentiles sectoriales...")
    df_sector_scores = compute_sector_scores(df_primary)

    print("4. Calculando promedios sectoriales...")
    df_with_sector_avgs = compute_sector_averages(df_sector_scores)

    print("5. Calculando percentiles indexados...")
    df_index_scores = compute_index_scores(df_with_sector_avgs)

    print("6. Calculando promedios por índice...")
    df_with_index_avgs = compute_index_averages(df_index_scores)

    print("7. Calculando score final...")
    df_final = compute_final_score(df_with_index_avgs)

    print("8. Actualizando tabla analysis...")
    upsert_analysis(df_final)

    print("ETL completado correctamente.")

if __name__ == "__main__":
    main()