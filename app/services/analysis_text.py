def generate_analysis_text(company, analysis):
    """
    Genera un análisis contextual basado en:
    - score_sector
    - score_index
    - score_final
    """

    name = company.name
    sector = company.sector

    score_sector = analysis["score_sector"]
    score_index = analysis["score_index"]
    score_final = analysis["score_final"]


    # Interpretación del score sectorial

    if score_sector >= 75:
        part_sector = (
            f"{name} destaca claramente dentro del sector {sector}, "
            "situándose entre las compañías con mejores métricas fundamentales."
        )
    elif score_sector >= 65:
        part_sector = (
            f"{name} muestra un desempeño sólido dentro del sector {sector}, "
            "con métricas por encima de la media."
        )
    elif score_sector >= 50:
        part_sector = (
            f"{name} presenta un perfil financiero razonable dentro del sector {sector}, "
            "alineado con la media del mercado."
        )
    elif score_sector >= 35:
        part_sector = (
            f"{name} se sitúa por debajo de la media del sector {sector}, "
            "con varios aspectos que requieren seguimiento."
        )
    else:
        part_sector = (
            f"{name} muestra un desempeño débil dentro del sector {sector}, "
            "ocupando posiciones bajas en la distribución sectorial."
        )


    # Interpretación del score indexado (si existe)

    if score_index is None:
        part_index = (
            "La empresa no pertenece a un índice principal, por lo que la comparación "
            "indexada no está disponible."
        )
    else:
        if score_index >= 75:
            part_index = (
                "En comparación con su índice de referencia, la compañía se sitúa entre las mejores."
            )
        elif score_index >= 65:
            part_index = (
                "Respecto a su índice de referencia, la empresa se posiciona por encima de la media."
            )
        elif score_index >= 50:
            part_index = (
                "Su posición dentro del índice es similar a la media del mercado."
            )
        elif score_index >= 35:
            part_index = (
                "Dentro del índice, la empresa se encuentra por debajo del promedio."
            )
        else:
            part_index = (
                "La compañía muestra un desempeño débil en comparación con su índice de referencia."
            )


    # Conclusión final

    if score_final >= 75:
        conclusion = (
            "En conjunto, la empresa destaca como una opción muy sólida, "
            "con fundamentos fuertes y una posición competitiva superior."
        )
    elif score_final >= 65:
        conclusion = (
            "En términos generales, la compañía presenta un perfil atractivo, "
            "con un equilibrio adecuado entre valoración, rentabilidad y riesgo."
        )
    elif score_final >= 50:
        conclusion = (
            "La empresa ofrece un perfil razonable, aunque con ciertos aspectos "
            "que conviene monitorizar antes de tomar decisiones más agresivas."
        )
    elif score_final >= 35:
        conclusion = (
            "El perfil global de la compañía es débil, con varias métricas que requieren atención."
        )
    else:
        conclusion = (
            "La compañía muestra señales de fragilidad tanto en sus métricas fundamentales "
            "como en su posición relativa. Se recomienda cautela."
        )


    # Ensamblado final

    final_text = f"{part_sector} {part_index} {conclusion}"

    return final_text