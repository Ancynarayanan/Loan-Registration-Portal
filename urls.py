from django.urls import path
from . import views

urlpatterns = [

    path("", views.loan_form, name="loan_form"),
    path("loan/<int:pk>/image/", views.loan_image, name="loan_image"),
    path("print/pdf/", views.branch_print_pdf, name="branch_print_pdf"),
]
