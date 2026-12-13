"""Super Admin views for managing Organizations and Users."""
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from apps.accounts.models import User
from apps.accounts.permissions import role_required
from apps.organizers.models import OrganizerProfile


@role_required(User.Role.SUPER_ADMIN)
def super_admin_dashboard_view(request):
    """Super Admin dashboard: manage all Organizations and Users."""
    organizations = OrganizerProfile.objects.select_related("user").all()
    users = User.objects.filter(role=User.Role.USER).order_by("-created_at")

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_org":
            org_name = request.POST.get("organization_name", "").strip()
            email = request.POST.get("email", "").strip().lower()
            phone = request.POST.get("phone_number", "").strip()
            password = request.POST.get("password", "")
            description = request.POST.get("description", "").strip()

            if not org_name or not email or not password:
                messages.error(request, "Organization name, email, and password are required.")
            elif User.objects.filter(email=email).exists():
                messages.error(request, "An account with this email already exists.")
            else:
                org_user = User.objects.create_user(
                    email=email,
                    full_name=org_name,
                    phone_number=phone,
                    password=password,
                    role=User.Role.ORGANIZER,
                )
                OrganizerProfile.objects.create(
                    user=org_user,
                    organization_name=org_name,
                    contact_email=email,
                    phone_number=phone,
                    description=description,
                )
                messages.success(request, f"Organization '{org_name}' created successfully.")
            return redirect("/super-admin/dashboard/")

        if action == "update_org":
            org_id = request.POST.get("org_id")
            org = get_object_or_404(OrganizerProfile, id=org_id)
            org.organization_name = request.POST.get("organization_name", org.organization_name).strip()
            org.phone_number = request.POST.get("phone_number", org.phone_number).strip()
            org.description = request.POST.get("description", org.description).strip()
            org.is_active = request.POST.get("is_active") == "on"
            org.save()
            org.user.full_name = org.organization_name
            org.user.is_active = org.is_active
            org.user.save()
            messages.success(request, f"Organization '{org.organization_name}' updated.")
            return redirect("/super-admin/dashboard/")

        if action == "delete_org":
            org_id = request.POST.get("org_id")
            org = get_object_or_404(OrganizerProfile, id=org_id)
            name = org.organization_name
            org.user.delete()
            messages.success(request, f"Organization '{name}' removed.")
            return redirect("/super-admin/dashboard/")

        if action == "delete_user":
            user_id = request.POST.get("user_id")
            target_user = get_object_or_404(User, id=user_id, role=User.Role.USER)
            email = target_user.email
            target_user.delete()
            messages.success(request, f"User '{email}' removed.")
            return redirect("/super-admin/dashboard/")

    return render(
        request,
        "admin/super_admin_dashboard.html",
        {
            "organizations": organizations,
            "users": users,
        },
    )

