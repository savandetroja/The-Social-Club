"""URL routing for events."""
from django.urls import path
from apps.events.views.public_views import event_list_view

app_name = "events"

urlpatterns = [
    path("", event_list_view, name="event_list"),
]
