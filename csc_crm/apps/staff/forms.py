from django import forms
from django.core.exceptions import ValidationError

from .models import Lead, LeadActivity, Attendance, Revenue


# LEAD 
class LeadForm(forms.ModelForm):

    class Meta:
        model = Lead
        exclude = ('created_at', 'updated_at')

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),

            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter lead name"
            }),

            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter 10-digit phone number"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter email (optional)"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    # Phone validation
    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if phone:
            if not phone.isdigit():
                raise ValidationError("Phone number must contain only digits")

            if len(phone) != 10:
                raise ValidationError("Phone number must be exactly 10 digits")

        return phone


# LEAD ACTIVITY
class LeadActivityForm(forms.ModelForm):

    class Meta:
        model = LeadActivity
        exclude = ('created_at',)

        widgets = {
            "lead": forms.Select(attrs={"class": "form-control"}),
            "staff": forms.Select(attrs={"class": "form-control"}),

            "activity_type": forms.Select(attrs={"class": "form-select"}),

            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter activity title"
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Enter description"
            }),
        }


# ATTENDANCE 
class AttendanceForm(forms.ModelForm):

    class Meta:
        model = Attendance
        exclude = ('date', 'created_at', 'updated_at')

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),

            "login_time": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "form-control"
            }),

            "logout_time": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "form-control"
            }),

            "break_minutes": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter break time in minutes"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    # Validation
    def clean(self):
        cleaned_data = super().clean()

        login = cleaned_data.get("login_time")
        logout = cleaned_data.get("logout_time")

        if login and logout:
            if logout < login:
                raise ValidationError("Logout time cannot be before login time")

        return cleaned_data


# REVENUE FORM
class RevenueForm(forms.ModelForm):

    class Meta:
        model = Revenue
        exclude = ('created_at', 'updated_at')

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),
            "lead": forms.Select(attrs={"class": "form-control"}),

            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter revenue amount"
            }),

            "source": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "CRM / Call / Website"
            }),

            "notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Optional notes"
            }),
        }

    # Amount validation
    def clean_amount(self):
        amount = self.cleaned_data.get("amount")

        if amount is not None and amount <= 0:
            raise ValidationError("Amount must be greater than 0")

        return amount