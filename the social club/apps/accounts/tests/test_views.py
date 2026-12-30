"""Tests for Super Admin, Organizer, User roles, landing page, events, and bookings."""
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile


class MultiRoleAndBookingTests(TestCase):
    """Test suite for Super Admin, Organizer, User, Landing, and Event Booking."""

    def setUp(self):
        self.client = Client()
        self.login_url = reverse("accounts:login")
        self.register_url = reverse("accounts:register")
        self.user_dashboard_url = reverse("accounts:user_dashboard")
        self.super_admin_dashboard_url = reverse("accounts:super_admin_dashboard")
        self.organizer_dashboard_url = reverse("organizers:dashboard")

        self.password = "StrongPass!2026"
        self.user = User.objects.create_user(
            email="user@example.com",
            full_name="Normal User",
            password=self.password,
        )
        self.super_admin = User.objects.create_superuser(
            email="superadmin@example.com",
            full_name="Super Admin",
            password=self.password,
        )
        self.org_user = User.objects.create_user(
            email="org@example.com",
            full_name="Tech Org",
            password=self.password,
            role=User.Role.ORGANIZER,
        )
        self.org_profile = OrganizerProfile.objects.create(
            user=self.org_user,
            organization_name="Tech Org",
            contact_email="org@example.com",
        )
        self.event = Event.objects.create(
            organizer=self.org_profile,
            title="Tech Summit",
            city="Ahmedabad",
            venue_name="Convention Center",
            event_date=timezone.now() + timezone.timedelta(days=5),
            ticket_price=500,
            total_tickets=50,
            available_tickets=50,
            is_published=True,
        )

    def test_landing_and_events_pages_public(self):
        res_landing = self.client.get("/")
        self.assertEqual(res_landing.status_code, 200)
        self.assertContains(res_landing, "Explore Events")

        res_events = self.client.get("/events/")
        self.assertEqual(res_events.status_code, 200)
        self.assertContains(res_events, "Tech Summit")

    def test_role_based_login_redirects(self):
        res_user = self.client.post(self.login_url, {"email": "user@example.com", "password": self.password})
        self.assertRedirects(res_user, self.user_dashboard_url)

        self.client.get(reverse("accounts:logout"))
        res_org = self.client.post(self.login_url, {"email": "org@example.com", "password": self.password})
        self.assertRedirects(res_org, self.organizer_dashboard_url)

        self.client.get(reverse("accounts:logout"))
        res_admin = self.client.post(self.login_url, {"email": "superadmin@example.com", "password": self.password})
        self.assertRedirects(res_admin, self.super_admin_dashboard_url)

    def test_cross_role_access_denied(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.super_admin_dashboard_url).status_code, 403)
        self.assertEqual(self.client.get(self.organizer_dashboard_url).status_code, 403)

    def test_user_can_book_event(self):
        self.client.force_login(self.user)
        res = self.client.post(reverse("bookings:book_event", args=[self.event.id]), {"quantity": 2})
        self.assertRedirects(res, self.user_dashboard_url)
        self.event.refresh_from_db()
        self.assertEqual(self.event.available_tickets, 48)
