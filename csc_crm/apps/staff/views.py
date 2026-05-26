from django.shortcuts import render
from django.utils import timezone
from django.db.models import Sum

from .models import Lead, Revenue, Attendance, Staff


def overview(request):

    # STAFF
    staff = Staff.objects.filter(status='active')


    # LEADS
    leads = Lead.objects.filter(staff__in=staff)


    # REVENUE
    revenue = Revenue.objects.filter(staff__in=staff)


    # ATTENDANCE (TODAY ONLY)
    today = timezone.now().date()

    attendance = Attendance.objects.filter(
        staff__in=staff,
        date=today
    )


    # LEAD STATUS CALCULATIONS
    lead_count = leads.count()

    new_leads = leads.filter(status="new").count()

    converted_leads = leads.filter(status="converted").count()

    pending_leads = leads.filter(
        status__in=["new", "assigned", "in_progress"]
    ).count()


    # REVENUE 
    total_revenue = revenue.aggregate(
        total=Sum('amount')
    )['total'] or 0


    # ATTENDANCE CALCULATION
    present_today = attendance.filter(status="present").count()

    absent_today = attendance.filter(status="absent").count()


    # RECENT DATA (UI TABLE)
    recent_leads = leads.select_related("staff")[:5]

    recent_revenue = revenue.select_related("staff")[:5]


    # CONTEXT
    context = {
        # STAFF
        "staff_count": staff.count(),

        # LEADS
        "lead_count": lead_count,
        "new_leads": new_leads,
        "converted_leads": converted_leads,
        "pending_leads": pending_leads,

        # REVENUE
        "total_revenue": total_revenue,

        # ATTENDANCE
        "present_today": present_today,
        "absent_today": absent_today,

        # RECENT DATA
        "recent_leads": recent_leads,
        "recent_revenue": recent_revenue,
    }

    return render(request, "staff_portal/overview.html", context)