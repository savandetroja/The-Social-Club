"""Authentication, landing, and user dashboard views for MORROW."""
from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect, render

from apps.accounts.forms import LoginForm, RegisterForm
from apps.accounts.models import User
from apps.accounts.permissions import anonymous_required, role_required
from apps.accounts.services import authenticate_and_login, register_user
from apps.bookings.models import Booking
from apps.events.models import Event


def landing_view(request):
    """Single-page public landing page for The Social Club."""
    featured_events = Event.objects.filter(is_published=True).select_related("organizer").order_by("event_date")[:3]
    return render(request, "public/landing.html", {"featured_events": featured_events})


@anonymous_required()
def login_view(request):
    """Handle login for SUPER_ADMIN, ORGANIZER, and USER roles."""
    form = LoginForm(request.POST or None)
    next_url = request.GET.get("next") or request.POST.get("next")

    if request.method == "POST" and form.is_valid():
        user, redirect_url = authenticate_and_login(
            request,
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
            remember_me=form.cleaned_data.get("remember_me", False),
        )
        if user is not None:
            if next_url and next_url.startswith("/") and user.is_user_role:
                return redirect(next_url)
            return redirect(redirect_url)
        form.add_error(None, "Invalid email address or password.")

    return render(request, "accounts/login.html", {"form": form, "next": next_url})


@anonymous_required()
def register_view(request):
    """Handle public registration for USER accounts only."""
    form = RegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        register_user(
            full_name=form.cleaned_data["full_name"],
            email=form.cleaned_data["email"],
            phone_number=form.cleaned_data["phone_number"],
            password=form.cleaned_data["password"],
        )
        messages.success(request, "Account created successfully. Please sign in.")
        return redirect("/login/")

    return render(request, "accounts/register.html", {"form": form})


def logout_view(request):
    """Destroy authenticated session and redirect to login."""
    logout(request)
    return redirect("/login/")


@role_required(User.Role.USER)
def user_dashboard_view(request):
    """User dashboard showing profile, all events, and booked tickets."""
    bookings = Booking.objects.filter(user=request.user).select_related("event", "event__organizer").order_by("-created_at")
    events = Event.objects.filter(is_published=True).select_related("organizer").order_by("event_date")
    return render(
        request,
        "accounts/user_dashboard.html",
        {"bookings": bookings, "events": events},
    )
