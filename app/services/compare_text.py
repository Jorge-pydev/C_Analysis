

def analyze_comparison(comparison: dict, symbolA: str, symbolB: str):

    strengths_A = []
    strengths_B = []
    ties = []

    block_messages = []

    # Frases por bloque
    block_phrases = {
        "liquidez": {
            "A": f"{symbolA} presenta una mejor posición de liquidez.",
            "B": f"{symbolB} presenta una mejor posición de liquidez.",
        },
        "riesgo": {
            "A": f"{symbolA} muestra un menor nivel de riesgo financiero.",
            "B": f"{symbolB} muestra un menor nivel de riesgo financiero.",
        },
        "valoracion": {
            "A": f"{symbolA} está más atractivamente valorada según los múltiplos.",
            "B": f"{symbolB} está más atractivamente valorada según los múltiplos.",
        },
        "rentabilidad": {
            "A": f"{symbolA} destaca en rentabilidad y eficiencia operativa.",
            "B": f"{symbolB} destaca en rentabilidad y eficiencia operativa.",
        },
        "tamano": {
            "A": f"{symbolA} es una compañía de mayor tamaño o ingresos.",
            "B": f"{symbolB} es una compañía de mayor tamaño o ingresos.",
        },
        "score_indice_sector": {
            "A": f"{symbolA} presenta un mejor desempeño relativo frente a su índice/sector.",
            "B": f"{symbolB} presenta un mejor desempeño relativo frente a su índice/sector.",
        }
    }

    # Recorrer bloques
    for block_name, block in comparison.items():

        winner = block["winner"]

        # Fortalezas por métrica
        for metric_name, m in block["metrics"].items():
            readable = metric_name.replace("_", " ")

            if m["winner"] == "A":
                strengths_A.append(readable)
            elif m["winner"] == "B":
                strengths_B.append(readable)
            else:
                ties.append(readable)

        # Conclusión por bloque
        if winner in ("A", "B"):
            if block_name in block_phrases:
                block_messages.append(block_phrases[block_name][winner])

    # Conclusión final
    final_conclusion = " ".join(block_messages) if block_messages else (
        f"No se observan diferencias claras entre {symbolA} y {symbolB} en los bloques analizados."
    )

    return {
        "strengths_A": strengths_A,
        "strengths_B": strengths_B,
        "ties": ties,
        "final_conclusion": final_conclusion,
    }