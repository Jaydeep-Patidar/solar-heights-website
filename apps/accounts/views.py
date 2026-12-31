from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy

from .forms import LoginForm, ProfileForm, UserCreateForm, UserUpdateForm
from .models import ActivityLog, User
from .permissions import log_activity, super_admin_required


class PlatformLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        log_activity(self.request.user, ActivityLog.Action.LOGIN, "auth", f"User {self.request.user.username} logged in.", obj=self.request.user, request=self.request)
        messages.success(self.request, f"Welcome back, {self.request.user.display_name}.")
        return response


@login_required
def logout_view(request):
    if request.method == "POST":
        log_activity(request.user, ActivityLog.Action.LOGOUT, "auth", f"User {request.user.username} logged out.", obj=request.user, request=request)
        logout(request)
        messages.info(request, "You have been signed out.")
        return redirect("accounts:login")
    return redirect("dashboard:home")


@login_required
def profile_view(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "profile", "Updated own profile.", obj=request.user, request=request)
            messages.success(request, "Profile updated successfully.")
            return redirect("accounts:profile")
    else:
        form = ProfileForm(instance=request.user)
    return render(request, "dashboard/accounts/profile.html", {"form": form})


@super_admin_required
def user_list_view(request):
    qs = User.objects.all().order_by("username")
    q = request.GET.get("q", "").strip()
    role = request.GET.get("role", "").strip()
    if q:
        qs = qs.filter(Q(username__icontains=q) | Q(first_name__icontains=q) | Q(last_name__icontains=q) | Q(email__icontains=q))
    if role:
        qs = qs.filter(role=role)
    paginator = Paginator(qs, 20)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "dashboard/accounts/user_list.html", {
        "page_obj": page_obj,
        "q": q,
        "role": role,
        "roles": User.Role.choices,
    })


@super_admin_required
def user_create_view(request):
    if request.method == "POST":
        form = UserCreateForm(request.POST)
        if form.is_valid():
            user = form.save()
            log_activity(request.user, ActivityLog.Action.CREATE, "users", f"Created user {user.username} ({user.get_role_display()}).", obj=user, request=request)
            messages.success(request, f"User '{user.username}' created successfully.")
            return redirect("accounts:user_list")
    else:
        form = UserCreateForm()
    return render(request, "dashboard/accounts/user_form.html", {"form": form, "title": "Add User"})


@super_admin_required
def user_edit_view(request, pk):
    user_obj = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        form = UserUpdateForm(request.POST, request.FILES, instance=user_obj)
        if form.is_valid():
            user_obj = form.save()
            log_activity(request.user, ActivityLog.Action.UPDATE, "users", f"Updated user {user_obj.username}.", obj=user_obj, request=request)
            messages.success(request, f"User '{user_obj.username}' updated.")
            return redirect("accounts:user_list")
    else:
        form = UserUpdateForm(instance=user_obj)
    return render(request, "dashboard/accounts/user_form.html", {"form": form, "title": f"Edit User: {user_obj.username}", "user_obj": user_obj})


@super_admin_required
def activity_log_list_view(request):
    qs = ActivityLog.objects.select_related("user").all()
    q = request.GET.get("q", "").strip()
    module = request.GET.get("module", "").strip()
    action = request.GET.get("action", "").strip()
    if q:
        qs = qs.filter(Q(description__icontains=q) | Q(user__username__icontains=q))
    if module:
        qs = qs.filter(module=module)
    if action:
        qs = qs.filter(action=action)
    modules = ActivityLog.objects.values_list("module", flat=True).distinct().order_by("module")
    paginator = Paginator(qs, 30)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "dashboard/accounts/activity_logs.html", {
        "page_obj": page_obj,
        "q": q,
        "module": module,
        "action": action,
        "modules": modules,
        "actions": ActivityLog.Action.choices,
    })
