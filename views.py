from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.http import HttpResponse
from django.template.loader import get_template
from django.conf import settings
from xhtml2pdf import pisa
import os
from datetime import datetime
from .models import LoanForm
from .forms import LoanFormForm


# ---------------- Utility helpers ----------------

def get_float(request, field_name):
    """Safely convert POST field to float"""
    try:
        return float(request.POST.get(field_name) or 0)
    except (ValueError, TypeError):
        return 0


def get_date(value):
    """Safely convert string to date"""
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return timezone.now().date()


def apply_filters(request, queryset):
    """Common filter logic for UI + PDF"""
    branch = request.GET.get("branch", "all")
    from_date = request.GET.get("from_date")
    to_date = request.GET.get("to_date")

    if branch != "all":
        queryset = queryset.filter(sub_register_office__iexact=branch)

    if from_date and to_date:
        queryset = queryset.filter(
            date__range=[get_date(from_date), get_date(to_date)]
        )
    else:
        queryset = queryset.filter(date=timezone.now().date())

    return queryset, branch, from_date, to_date


# ---------------- Main Form View ----------------

def loan_form(request):

    logo_path = os.path.join(settings.BASE_DIR, 'static/images/logo.png')

    if request.method == "POST":
        form = LoanFormForm(request.POST)

        if form.is_valid():
            loan = form.save(commit=False)

            # ----------- Numeric fields (backend safety) -----------
            numeric_fields = [
                "fees_amount", "reg_fees", "oa_fees", "print_fee",
                "office_print", "other_expense", "total_amount",
                "stamp", "fees", "com", "cd", "dw", "flag",
                "total_epayment", "today_expense",
                "total_balance_amount", "old_balance",
                "today_balance", "closing_balance",
                "office_today_amount", "office_total_amount",
                "office_balance"
            ]

            for field in numeric_fields:
                setattr(loan, field, get_float(request, field))

            # ----------- FIX: fees field mismatch -----------
            # Frontend uses "amount" → map to fees_amount
            if not loan.fees_amount:
                loan.fees_amount = get_float(request, "amount")

            # ----------- Safe assignments -----------
            loan.date = get_date(request.POST.get("date"))
            loan.status = request.POST.get("status", "Pending")
            loan.online = request.POST.get("online", "")
            loan.offline = request.POST.get("offline", "")
            loan.signature = request.POST.get("signature", "")
            loan.remarks = request.POST.get("remarks", "")
            loan.old_balance_reason = request.POST.get("old_balance_reason", "")

            loan.save()
            return redirect("loan_form")

    else:
        form = LoanFormForm()

    # ---------------- Filters ----------------
    loans_qs = LoanForm.objects.all().order_by("-date", "-id")
    loans, branch, from_date, to_date = apply_filters(request, loans_qs)

    # ---------------- Branch List ----------------
    db_branches = (
        LoanForm.objects
        .exclude(sub_register_office__isnull=True)
        .exclude(sub_register_office__exact="")
        .values_list("sub_register_office", flat=True)
        .distinct()
    )

    static_branches = [
        "Kollemcode","Palugal","Arumanai","Marthandam","Thiruvattar",
        "Verkilambi","Munchirai","Karungal","Palliyadi","Thuckalay",
        "Eraniel","Colachel","Manavalakurichi","Rajakkamangalam",
        "Nagercoil","Edalakudi","Kottaram","Thovalai","Boothapandy"
    ]

    branches = sorted(set(b.strip() for b in db_branches) | set(static_branches))

    context = {
        "form": form,
        "branches": branches,
        "loan_forms": loans,
        "branch": branch,
        "from_date": from_date,
        "to_date": to_date,
        "logo_path": logo_path,
    }

    return render(request, "index.html", context)


# ---------------- Loan Image ----------------

def loan_image(request, pk):
    loan = get_object_or_404(LoanForm, pk=pk)
    return render(request, "loan_image.html", {"loan": loan})


# ---------------- PDF View ----------------

def branch_print_pdf(request):

    loans_qs = LoanForm.objects.all().order_by("-date", "-id")
    loans, branch, from_date, to_date = apply_filters(request, loans_qs)

    template_path = "branch_pdf.html"
    context = {
        "loans": loans,
        "branch": branch,
        "from_date": from_date,
        "to_date": to_date,
    }

    html = get_template(template_path).render(context)

    response = HttpResponse(content_type="application/pdf")
    filename = f"{branch}_report.pdf" if branch != "all" else "all_branches_report.pdf"
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    def link_callback(uri, rel):
        if uri.startswith(settings.STATIC_URL):
            path = os.path.join(settings.BASE_DIR, "static", uri.replace(settings.STATIC_URL, ""))
        elif uri.startswith(settings.MEDIA_URL):
            path = os.path.join(settings.MEDIA_ROOT, uri.replace(settings.MEDIA_URL, ""))
        else:
            path = uri

        return path if os.path.exists(path) else None

    pisa_status = pisa.CreatePDF(html, dest=response, link_callback=link_callback)

    if pisa_status.err:
        return HttpResponse("PDF generation error")

    return response
