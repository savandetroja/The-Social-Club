# The Social Club — Event Management & Ticket Booking System

A full-stack **Event Management & Ticket Booking System** built with **Django**, **PostgreSQL**, **HTML5**, **CSS3**, and **Vanilla JavaScript**.

The platform supports three roles—**Super Admin**, **Organizer**, and **User**—covering event publishing, ticket discovery, bookings, and account management.

---

## Features

- **Authentication & Role-Based Access Control (RBAC)**
  - Email-based login and registration with PBKDF2-SHA256 password hashing
  - Role separation: `SUPER_ADMIN`, `ORGANIZER`, and `USER`
  - Server-side access protection for all dashboards and routes
- **Organizer Management**
  - Dedicated organizer profiles linked one-to-one with user accounts
  - Organization details, contact info, and active status management
- **Event Management**
  - Create, update, and publish events with venue, city, date/time, price, and ticket capacity
  - Real-time tracking of `total_tickets` and `available_tickets`
- **Ticket Bookings**
  - User ticket booking workflow with quantity selection and automatic total calculation
  - Booking status tracking (`CONFIRMED` / `CANCELLED`)
- **Admin Oversight**
  - Built-in Django Admin panel (`/admin/`) for managing users, roles, organizations, events, and bookings

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11+, Django 5.x |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Database | PostgreSQL (with SQLite fallback for local testing) |
| Version Control | Git & GitHub |

---

## Database Schema Overview

Core application tables managed via Django ORM:

1. **`users`** — Accounts across `SUPER_ADMIN`, `ORGANIZER`, and `USER` roles
2. **`organizer_profiles`** — Organization details (`1 : 0..1` with `users`)
3. **`events`** — Events created by organizers (`1 : N` from `organizer_profiles`)
4. **`bookings`** — Ticket bookings placed by users for events (`N : 1` with `users` and `events`)

---

## Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/savandetroja/The-Social-Club.git
cd "The-Social-Club/the social club"
```

### 2. Create & Activate Virtual Environment
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and update your values (`SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`).
*(If `DB_NAME` is left blank in development, Django automatically falls back to SQLite.)*

### 5. Run Migrations & Create Admin Account
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Start the Development Server
```bash
python manage.py runserver
```
Open **`http://127.0.0.1:8000`** in your browser.

---

## Contributors

- **Savan Detroja** — Marwadi University (M.C.A. 2026–27)
- **Jevin Parmar**

---

## License

This project is developed for academic and educational purposes.
