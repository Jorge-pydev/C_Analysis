
#formateadores para cifras
def format_market_cap(value):
    if value is None:
        return "—"

    trillion = 1_000_000_000_000
    billion = 1_000_000_000

    if value >= trillion:
        return f"{value / trillion:.2f} T"
    return f"{value / billion:.2f} B"


def format_revenue(value):
    if value is None:
        return "—"

    trillion = 1_000_000_000_000
    billion = 1_000_000_000

    if value >= trillion:
        return f"{value / trillion:.2f} T"
    return f"{value / billion:.2f} B"


def format_ratio(value):
    if value is None:
        return "—"
    return f"{value:.2f}"


def format_percentage(value):
    if value is None:
        return "—"
    return f"{value * 100:.2f}%"


# Alias específicos para claridad semántica
format_pe = format_ratio
format_pb = format_ratio
format_ps = format_ratio
format_quick_ratio = format_ratio
format_current_ratio = format_ratio
format_debt_to_equity = format_ratio

format_dividend_yield = format_percentage
format_roe = format_percentage
format_roa = format_percentage
format_profit_margin = format_percentage
format_operating_margin = format_percentage
format_gross_margin = format_percentage
format_ebitda_margin = format_percentage