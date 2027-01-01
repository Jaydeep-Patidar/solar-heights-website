from django.http import Http404, JsonResponse
from django.shortcuts import render

from apps.core.context_processors import get_modules_map
from .forms import SolarCalculatorInputForm
from .models import SolarCalculatorSettings
from .services import calculate_solar_estimate


def _require_module():
    if not get_modules_map().get("calculator", True):
        raise Http404("Solar calculator is currently disabled.")


def calculator_view(request):
    _require_module()
    lang = getattr(request, "LANGUAGE_CODE", "en")
    cfg = SolarCalculatorSettings.get_solo()
    result = None

    if request.method == "POST":
        form = SolarCalculatorInputForm(request.POST, lang=lang)
        if form.is_valid():
            cd = form.cleaned_data
            try:
                result = calculate_solar_estimate(
                    monthly_bill=cd.get("monthly_bill"),
                    tariff_per_unit=cd.get("tariff_per_unit") or cfg.default_electricity_tariff,
                    monthly_consumption_kwh=cd.get("monthly_consumption_kwh"),
                    customer_category=cd.get("customer_category") or "residential",
                    system_type=cd.get("system_type") or "on_grid",
                    location=cd.get("location") or "",
                    settings_obj=cfg,
                )
            except ValueError as exc:
                form.add_error(None, str(exc))
    else:
        form = SolarCalculatorInputForm(initial={"tariff_per_unit": cfg.default_electricity_tariff}, lang=lang)

    return render(request, "public/calculator.html", {
        "form": form,
        "result": result,
        "calc_settings": cfg,
    })


def calculator_api_view(request):
    _require_module()
    if request.method != "POST":
        return JsonResponse({"error": "POST required."}, status=405)
    cfg = SolarCalculatorSettings.get_solo()
    form = SolarCalculatorInputForm(request.POST)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors}, status=400)
    cd = form.cleaned_data
    try:
        result = calculate_solar_estimate(
            monthly_bill=cd.get("monthly_bill"),
            tariff_per_unit=cd.get("tariff_per_unit") or cfg.default_electricity_tariff,
            monthly_consumption_kwh=cd.get("monthly_consumption_kwh"),
            customer_category=cd.get("customer_category") or "residential",
            system_type=cd.get("system_type") or "on_grid",
            location=cd.get("location") or "",
            settings_obj=cfg,
        )
    except ValueError as exc:
        return JsonResponse({"error": str(exc)}, status=400)
    return JsonResponse(result)
