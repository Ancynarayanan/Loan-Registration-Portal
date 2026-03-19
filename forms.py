from django import forms
from .models import LoanForm


class LoanFormForm(forms.ModelForm):
    class Meta:
        model = LoanForm


        fields = [
            "bank_name",
            "loan_type",
            "date",
            "status",
            "name",
            "sub_register_office",
            "loan_amount",
            "document_type",
            "mobile",
            "credit",
            "witness1",
            "witness2",
            "remarks",
            "signature",
        ]

        widgets = {
            "bank_name": forms.Select(attrs={"class": "form-select"}),
            "loan_type": forms.TextInput(attrs={"class": "form-control"}),

            "date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "status": forms.RadioSelect(),

            "name": forms.TextInput(attrs={"class": "form-control"}),

            "sub_register_office": forms.Select(
                attrs={"class": "form-select"}
            ),

            "loan_amount": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "document_type": forms.Select(
                attrs={"class": "form-select"}
            ),

            "mobile": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "maxlength": "10",
                    "pattern": "[0-9]{10}",
                }
            ),

            "credit": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "witness1": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "witness2": forms.TextInput(
                attrs={"class": "form-control"}
            ),

            "remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                }
            ),

            "signature": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }



    def clean_mobile(self):
        mobile = self.cleaned_data.get("mobile")
        if mobile and len(mobile) != 10:
            raise forms.ValidationError("Mobile number must be 10 digits")
        return mobile
