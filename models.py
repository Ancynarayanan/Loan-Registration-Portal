from django.db import models


class LoanForm(models.Model):

    STATUS_CHOICES = (
        ("Finished", "Finished"),
        ("Pending", "Pending"),
        ("Credited", "Credited"),
    )


    bank_name = models.CharField(max_length=100, blank=True)
    loan_type = models.CharField(max_length=100, blank=True)

    date = models.DateField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        blank=True,
        null=True
    )

    name = models.CharField(max_length=200, blank=True)
    sub_register_office = models.CharField(max_length=100, blank=True)
    loan_amount = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True
    )

    document_type = models.CharField(max_length=50, blank=True)
    mobile = models.CharField(max_length=15, blank=True)

    amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    credit = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    witness1 = models.CharField(max_length=200, blank=True)
    witness2 = models.CharField(max_length=200, blank=True)

    # ---------- EXPENSES ----------
    reg_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    oa_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    print_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    office_print = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    other_expense = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    total_amount = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    # ---------- E-PAYMENT ----------
    stamp = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    fees = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    com = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    cd = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    dw = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    flag = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    total_epayment = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    online = models.CharField(max_length=200, blank=True)
    offline = models.CharField(max_length=200, blank=True)

    # ---------- BALANCE ----------
    fees_amount = models.DecimalField(
        max_digits=12, decimal_places=2, blank=True, null=True
    )
    today_expense = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    total_balance_amount = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    old_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )
    old_balance_reason = models.TextField(
        blank=True, null=True
    )

    today_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )
    closing_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    office_today_amount = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )
    office_total_amount = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )
    office_balance = models.DecimalField(
        max_digits=12, decimal_places=2, default=0
    )

    # ---------- OPTIONAL ----------
    remarks = models.TextField(blank=True, null=True)
    prepared_by = models.TextField(blank=True, null=True)
    signature = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name or "Loan Entry"


