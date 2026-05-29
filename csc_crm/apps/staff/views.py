from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.db.models import Sum
from django.http import HttpResponse
import csv
from .models import Staff, Lead, Revenue, Attendance, Skill


# DASHBOARD

def overview(request, staff_id=None):

    staff = None

    if staff_id:
        staff = get_object_or_404(Staff, id=staff_id)
    else:
        staff = Staff.objects.filter(status="active").first()

    # SAFE CHECK (IMPORTANT)
    if not staff:
        return render(request, "staff_portal/overview.html", {
            "error": "No staff found"
        })

    leads = Lead.objects.filter(staff=staff)

    assigned_leads = leads.filter(status="assigned").count()
    converted_leads = leads.filter(status="converted").count()
    pending_leads = leads.filter(status__in=["new", "assigned", "in_progress"]).count()

    revenue_qs = Revenue.objects.filter(staff=staff)

    total_revenue = revenue_qs.aggregate(total=Sum("amount"))["total"] or 0

    now = timezone.now()

    this_month_revenue = revenue_qs.filter(
        created_at__month=now.month,
        created_at__year=now.year
    ).aggregate(total=Sum("amount"))["total"] or 0

    last_month_revenue = revenue_qs.filter(
        created_at__month=(now.month - 1 if now.month > 1 else 12),
        created_at__year=now.year
    ).aggregate(total=Sum("amount"))["total"] or 0

    skills = Skill.objects.filter(staff=staff)

    context = {
        "staff": staff,
        "assigned_leads": assigned_leads,
        "converted_leads": converted_leads,
        "pending_leads": pending_leads,
        "total_revenue": total_revenue,
        "this_month_revenue": this_month_revenue,
        "last_month_revenue": last_month_revenue,
        "skills": skills,
    }

    return render(request, "staff_portal/overview.html", context)


# EDIT

def staff_edit(request, id):

    staff = get_object_or_404(Staff, id=id)

    return render(request, "staff/edit.html", {
        "staff": staff
    })


# EXPORT CSV

def staff_export(request, id):

    staff = get_object_or_404(Staff, id=id)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{staff.name}_report.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Name', 'Email', 'Phone', 'Department', 'Rating'
    ])

    writer.writerow([
        staff.name,
        staff.email,
        staff.phone,
        staff.department,
        staff.performance_rating
    ])

    return response