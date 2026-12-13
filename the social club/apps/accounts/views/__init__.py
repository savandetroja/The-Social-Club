"""Package initialization for accounts.views."""
from .auth_views import (
    landing_view,
    login_view,
    logout_view,
    register_view,
    user_dashboard_view,
)
from .super_admin_views import super_admin_dashboard_view

__all__ = [
    "landing_view",
    "login_view",
    "register_view",
    "logout_view",
    "user_dashboard_view",
    "super_admin_dashboard_view",
]
