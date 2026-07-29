from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import datetime
from app.utils import formatters

# formateadores para toda la plataforma

templates = Jinja2Templates(directory="app/templates")


templates.env.globals["now"] = datetime.datetime.now

templates.env.filters["marketcap"] = formatters.format_market_cap
templates.env.filters["revenue"] = formatters.format_revenue

templates.env.filters["pe"] = formatters.format_pe
templates.env.filters["pb"] = formatters.format_pb
templates.env.filters["ps"] = formatters.format_ps

templates.env.filters["quick"] = formatters.format_quick_ratio
templates.env.filters["current"] = formatters.format_current_ratio
templates.env.filters["debt"] = formatters.format_debt_to_equity

templates.env.filters["divyield"] = formatters.format_dividend_yield
templates.env.filters["roe"] = formatters.format_roe
templates.env.filters["roa"] = formatters.format_roa
templates.env.filters["profit"] = formatters.format_profit_margin
templates.env.filters["operating"] = formatters.format_operating_margin
templates.env.filters["gross"] = formatters.format_gross_margin
templates.env.filters["ebitda"] = formatters.format_ebitda_margin

def render_metric(metric_name, value):
    if value is None:
        return "—"

    mapping = {
        "market_cap": "marketcap",
        "revenue": "revenue",
        "pe_ratio": "pe",
        "pb_ratio": "pb",
        "ps_ratio": "ps",
        "quick_ratio": "quick",
        "current_ratio": "current",
        "debt_to_equity": "debt",
        "dividend_yield": "divyield",
        "roe": "roe",
        "roa": "roa",
        "profit_margin": "profit",
        "operating_margin": "operating",
        "gross_margin": "gross",
        "ebitda_margin": "ebitda",
        "score_final": None,
    }

    flt = mapping.get(metric_name)

    if flt:
        return templates.env.filters[flt](value)

    return value

templates.env.globals["render_metric"] = render_metric

#Función para optimizar el código de los routers.

def render(template_name: str, request: Request, context: dict | None = None):
    # contexto base que viene del middleware
    base_context = {
        "request": request,
        "user": getattr(request.state, "user", None),
    }

    # contexto específico de la vista
    view_context = context or {}

    # combinación final
    final_context = {**base_context, **view_context}

    return templates.TemplateResponse(template_name, final_context)
