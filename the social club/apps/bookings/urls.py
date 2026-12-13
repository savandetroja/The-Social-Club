"""URL routing for bookings."""
from django.urls import path
from apps.bookings.views.booking_views import book_event_view

app_name = "bookings"

urlpatterns = [
    path("book/<int:event_id>/", book_event_view, name="book_event"),
]
