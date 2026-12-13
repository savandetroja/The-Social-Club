"""Public event discovery views."""
from django.shortcuts import render

from apps.events.models import Event


def event_list_view(request):
    """Public page listing all published events."""
    events = Event.objects.filter(is_published=True).select_related("organizer").order_by("event_date")
    return render(request, "events/event_list.html", {"events": events})

