from functools import wraps
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.utils.encoding import force_str

from .models import ActivityLog


def get_client_ip(request):
    if request is None:
        return None
    xff = request.META.get("HTTP_X_FORWARDED_FOR")
    if xff:
        return xff.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


def log_activity(user, action, module, description, obj=None, request=None):
    return ActivityLog.objects.create(
        user=user if getattr(user, "is_authenticated", False) else None,
        action=action,
        module=module,
        object_type=obj.__class__.__name__ if obj is not None else "",
        object_id=force_str(obj.pk) if obj is not None and getattr(obj, "pk", None) is not None else "",
        description=description,
        ip_address=get_client_ip(request),
    )


def role_required(*allowed_roles):
    """Enforce backend RBAC on function-based views."""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect_to_login(request.get_full_path())
            if request.user.is_superuser or request.user.is_super_admin:
                return view_func(request, *args, **kwargs)
            if request.user.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            raise PermissionDenied("You do not have permission to access this resource.")
        return _wrapped
    return decorator


def dashboard_access_required(view_func):
    """Any active staff/dashboard role can access the dashboard shell."""
    return role_required("super_admin", "admin", "content_manager", "sales_staff")(view_func)


def content_manager_required(view_func):
    return role_required("super_admin", "admin", "content_manager")(view_func)


def sales_or_admin_required(view_func):
    return role_required("super_admin", "admin", "sales_staff")(view_func)


def admin_required(view_func):
    return role_required("super_admin", "admin")(view_func)


def super_admin_required(view_func):
    return role_required("super_admin")(view_func)


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    allowed_roles: tuple[str, ...] = ()

    def test_func(self):
        user = self.request.user
        if not user.is_authenticated:
            return False
        if user.is_superuser or user.is_super_admin:
            return True
        if not self.allowed_roles:
            return True
        return user.role in self.allowed_roles

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        raise PermissionDenied("You do not have permission to access this resource.")


class DashboardAccessMixin(RoleRequiredMixin):
    allowed_roles = ("super_admin", "admin", "content_manager", "sales_staff")


class ContentManagerMixin(RoleRequiredMixin):
    allowed_roles = ("super_admin", "admin", "content_manager")


class SalesOrAdminMixin(RoleRequiredMixin):
    allowed_roles = ("super_admin", "admin", "sales_staff")


class AdminRequiredMixin(RoleRequiredMixin):
    allowed_roles = ("super_admin", "admin")


class SuperAdminRequiredMixin(RoleRequiredMixin):
    allowed_roles = ("super_admin",)
