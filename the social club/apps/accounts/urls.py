"""URL routing for accounts and dashboards."""
from django.urls import path

from apps.accounts.views import (
    landing_view,
    login_view,
    logout_view,
    register_view,
    super_admin_dashboard_view,
    user_dashboard_view,
)

app_name = "accounts"

urlpatterns = [
    path("", landing_view, name="landing"),
    path("login/", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("logout/", logout_view, name="logout"),
    path("dashboard/", user_dashboard_view, name="user_dashboard"),
    path("super-admin/dashboard/", super_admin_dashboard_view, name="super_admin_dashboard"),
]
