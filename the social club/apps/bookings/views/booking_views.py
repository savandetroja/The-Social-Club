"""Ticket booking views for authenticated users."""
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect

from apps.accounts.models import User
from apps.accounts.permissions import role_required
from apps.bookings.models import Booking
from apps.events.models import Event


@role_required(User.Role.USER)
def book_event_view(request, event_id):
    """Book tickets for a specific event (USER role only)."""
    event = get_object_or_404(Event, id=event_id, is_published=True)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity", 1) or 1)
        if quantity < 1:
            messages.error(request, "Quantity must be at least 1.")
            return redirect("/events/")

        with transaction.atomic():
            event = Event.objects.select_for_update().get(id=event.id)
            if event.available_tickets < quantity:
                messages.error(request, "Not enough tickets available.")
                return redirect("/events/")

            total_amount = event.ticket_price * quantity
            Booking.objects.create(
                user=request.user,
                event=event,
                quantity=quantity,
                total_amount=total_amount,
                status=Booking.Status.CONFIRMED,
            )
            event.available_tickets -= quantity
            event.save()

        messages.success(request, f"Successfully booked {quantity} ticket(s) for {event.title}!")
        return redirect("/dashboard/")

    return redirect("/events/")

