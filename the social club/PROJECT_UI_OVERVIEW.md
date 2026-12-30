# The Social Club — Complete Project Analysis & UI Context

This document provides a complete technical and functional overview of **The Social Club** (Event Management & Ticket Booking System) so it can be used as context to design a modern, high-craft UI/UX.

---

## 1. Project Overview & Tech Stack

- **Project Name:** The Social Club
- **Type:** Multi-Role Event Management & Ticket Booking Web Application
- **Backend:** Python, Django (`config/settings/base.py`, `development.py`, `production.py`, `testing.py`)
- **Database:** PostgreSQL (with SQLite fallback for local testing)
- **Frontend:** Semantic HTML5 (Django Templates), CSS3 (Vanilla, modular), Vanilla JavaScript (ES6+)
- **Constraints:** No React, Next.js, Bootstrap, or external UI frameworks.

---

## 2. User Roles & Authentication Flow

All three roles log in from the **same unified Login page (`/login/`)** using **Email + Password**:

1. **Super Admin (`SUPER_ADMIN`)**
   - Created via `python3 manage.py createsuperuser`.
   - Redirected to `/super-admin/dashboard/` after login.
   - **Capabilities:** Create, edit, update, and remove **Organizations**; view and remove **Users**.
2. **Organization (`ORGANIZER`)**
   - Created by Super Admin (creates both a `User` with `role=ORGANIZER` and an `OrganizerProfile`).
   - Redirected to `/organizer/dashboard/` after login.
   - **Capabilities:** Create, edit, update, and delete **their own Events**; view **Users who booked tickets for their events** and cancel bookings.
3. **User (`USER`)**
   - Registers publicly via `/register/` (always assigned `role=USER`).
   - Redirected to `/dashboard/` after login (or `?next=...` if redirected from booking).
   - **Capabilities:** View their **Profile**, browse **All Upcoming Events**, book tickets, and view **My Booked Tickets**.

---

## 3. Database Models & Relationships

- **`User` (`apps/accounts/models/user.py`, table `users`)**
  - `id`, `full_name`, `email` (unique, login identifier), `phone_number`, `password` (hashed), `role` (`SUPER_ADMIN` | `ORGANIZER` | `USER`), `is_active`, `is_staff`, `created_at`, `updated_at`.
- **`OrganizerProfile` (`apps/organizers/models/organizer.py`, table `organizer_profiles`)**
  - `user` (OneToOne -> `User`), `organization_name`, `description`, `contact_email`, `phone_number`, `is_active`, `created_at`, `updated_at`.
- **`Event` (`apps/events/models/event.py`, table `events`)**
  - `organizer` (ForeignKey -> `OrganizerProfile`), `title`, `description`, `city`, `venue_name`, `event_date`, `ticket_price`, `total_tickets`, `available_tickets`, `is_published`, `created_at`, `updated_at`.
- **`Booking` (`apps/bookings/models/booking.py`, table `bookings`)**
  - `user` (ForeignKey -> `User`), `event` (ForeignKey -> `Event`), `quantity`, `total_amount`, `status` (`CONFIRMED` | `CANCELLED`), `created_at`.

---

## 4. URLs & Page Connections

| URL | View | Access | Template |
|---|---|---|---|
| `/` | `landing_view` | Public | `templates/public/landing.html` |
| `/events/` | `event_list_view` | Public | `templates/events/event_list.html` |
| `/login/` | `login_view` | Guest (authenticated users redirected by role) | `templates/accounts/login.html` |
| `/register/` | `register_view` | Guest | `templates/accounts/register.html` |
| `/logout/` | `logout_view` | Any (destroys session -> `/login/`) | — |
| `/dashboard/` | `user_dashboard_view` | `USER` only | `templates/accounts/user_dashboard.html` |
| `/organizer/dashboard/` | `organizer_dashboard_view` | `ORGANIZER` only | `templates/organizer/dashboard.html` |
| `/super-admin/dashboard/` | `super_admin_dashboard_view` | `SUPER_ADMIN` only | `templates/admin/super_admin_dashboard.html` |
| `/bookings/book/<event_id>/` | `book_event_view` | `USER` only (POST) | Redirects to `/dashboard/` |

---

## 5. Current Templates & Static Assets

### Templates (`templates/`)
- `templates/base/auth_base.html` — Shared layout for Login & Register
- `templates/public/landing.html` — Single-page landing page with navbar, hero, side "Book Events" CTA (redirects to `/login/?next=/events/` if guest), and feature cards
- `templates/events/event_list.html` — Public event catalog with "Book Ticket" / "Login to Book" buttons
- `templates/accounts/login.html` — Email, Password (with Show/Hide toggle), Remember Me, Forgot Password link, Sign Up link
- `templates/accounts/register.html` — Full Name, Email, Phone, Password (with 4 live checkboxes: Capital, Small, Number, Special character), Confirm Password, Terms checkbox
- `templates/accounts/user_dashboard.html` — Profile summary, All Upcoming Events table with Book Ticket, My Booked Tickets table
- `templates/organizer/dashboard.html` — Create Event form, My Events table (inline edit/delete), Users Who Booked My Events table (with Cancel)
- `templates/admin/super_admin_dashboard.html` — Create Organization form, Manage Organizations table (inline edit/remove), Manage Users table (remove)

### Static Files (`static/`)
- `static/css/base/variables.css` — CSS custom properties (colors, radii, shadows, Inter font)
- `static/css/pages/auth.css` — Auth card, inputs, password checklist, buttons, responsive styles
- `static/js/pages/auth.js` — Show/Hide password toggle, live 4-rule password checklist, confirm password match validation

---

## 6. How Everything Connects (End-to-End Flow)

1. **Guest visits `/`** -> Sees The Social Club landing page -> Clicks **Book Events** -> Redirected to `/login/?next=/events/`.
2. **New User** clicks **Create an account** (`/register/`) -> Registers with `USER` role -> Redirected to `/login/`.
3. **User logs in** -> Redirected to `/dashboard/` -> Views Profile, All Upcoming Events, and Booked Tickets -> Clicks **Book Ticket** (`POST /bookings/book/<id>/`) -> Atomic transaction decrements `available_tickets` and creates `Booking`.
4. **Super Admin logs in** -> Redirected to `/super-admin/dashboard/` -> Creates/updates/removes Organizations and Users.
5. **Organization logs in** -> Redirected to `/organizer/dashboard/` -> Creates/updates/deletes their own Events and manages Bookings for their events.

