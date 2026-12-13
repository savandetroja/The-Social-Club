"""URL routing for organizers."""
from django.urls import path
from apps.organizers.views.organizer_views import organizer_dashboard_view

app_name = "organizers"

urlpatterns = [
    path("dashboard/", organizer_dashboard_view, name="dashboard"),
]
