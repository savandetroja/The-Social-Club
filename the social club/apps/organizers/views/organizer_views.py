"""Organizer views for managing their own events and event bookings."""
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from apps.accounts.models import User
from apps.accounts.permissions import role_required
from apps.bookings.models import Booking
from apps.events.models import Event


@role_required(User.Role.ORGANIZER)
def organizer_dashboard_view(request):
    """Organization dashboard: manage own events and view/manage ticket bookings."""
    organizer = request.user.organizer_profile
    events = Event.objects.filter(organizer=organizer).order_by("-created_at")
    bookings = Booking.objects.filter(event__organizer=organizer).select_related("user", "event").order_by("-created_at")

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_event":
            title = request.POST.get("title", "").strip()
            city = request.POST.get("city", "").strip()
            venue_name = request.POST.get("venue_name", "").strip()
            event_date = request.POST.get("event_date")
            ticket_price = request.POST.get("ticket_price", "0")
            total_tickets = int(request.POST.get("total_tickets", 100) or 100)
            description = request.POST.get("description", "").strip()

            if not title or not city or not venue_name or not event_date:
                messages.error(request, "Title, city, venue, and date are required.")
            else:
                Event.objects.create(
                    organizer=organizer,
                    title=title,
                    city=city,
                    venue_name=venue_name,
                    event_date=event_date,
                    ticket_price=ticket_price,
                    total_tickets=total_tickets,
                    available_tickets=total_tickets,
                    description=description,
                    is_published=True,
                )
                messages.success(request, f"Event '{title}' created.")
            return redirect("/organizer/dashboard/")

        if action == "update_event":
            event_id = request.POST.get("event_id")
            event = get_object_or_404(Event, id=event_id, organizer=organizer)
            event.title = request.POST.get("title", event.title).strip()
            event.city = request.POST.get("city", event.city).strip()
            event.venue_name = request.POST.get("venue_name", event.venue_name).strip()
            event.ticket_price = request.POST.get("ticket_price", event.ticket_price)
            event.is_published = request.POST.get("is_published") == "on"
            event.save()
            messages.success(request, f"Event '{event.title}' updated.")
            return redirect("/organizer/dashboard/")

        if action == "delete_event":
            event_id = request.POST.get("event_id")
            event = get_object_or_404(Event, id=event_id, organizer=organizer)
            title = event.title
            event.delete()
            messages.success(request, f"Event '{title}' deleted.")
            return redirect("/organizer/dashboard/")

        if action == "cancel_booking":
            booking_id = request.POST.get("booking_id")
            booking = get_object_or_404(Booking, id=booking_id, event__organizer=organizer)
            if booking.status != Booking.Status.CANCELLED:
                booking.status = Booking.Status.CANCELLED
                booking.save()
                booking.event.available_tickets += booking.quantity
                booking.event.save()
                messages.success(request, f"Booking #{booking.id} cancelled.")
            return redirect("/organizer/dashboard/")

    return render(
        request,
        "organizer/dashboard.html",
        {
            "organizer": organizer,
            "events": events,
            "bookings": bookings,
        },
    )

