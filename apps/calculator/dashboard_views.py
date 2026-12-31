from django.contrib import messages
from django.core.cache import cache
from django.shortcuts import redirect, render

from apps.accounts.models import ActivityLog
from apps.accounts.permissions import admin_required, log_activity
from .forms import SolarCalculatorSettingsForm
from .models import SolarCalculatorSettings


@admin_required
def calculator_settings_view(request):
    instance = SolarCalculatorSettings.get_solo()
    if request.method == "POST":
        form = SolarCalculatorSettingsForm(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save()
            cache.delete("singleton_SolarCalculatorSettings")
            log_activity(request.user, ActivityLog.Action.UPDATE, "calculator", "Updated solar calculator assumptions.", obj=obj, request=request)
            messages.success(request, "Solar calculator assumptions updated.")
            return redirect("dashboard:calculator_settings")
    else:
        form = SolarCalculatorSettingsForm(instance=instance)
    return render(request, "dashboard/settings/calculator_settings.html", {"form": form})
