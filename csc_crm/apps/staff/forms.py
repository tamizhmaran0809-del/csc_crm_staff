from django import forms
from django.core.exceptions import ValidationError
from .models import Lead, LeadActivity, Attendance, Revenue, Skill, Staff


# ===== STAFF FORM =====
class StaffForm(forms.ModelForm):

    class Meta:
        model = Staff
        fields = [
            "name",
            "employee_id",
            "email",
            "phone",
            "department",
            "reporting_manager",
            "profile_image",
            "joining_date",
            "is_online",
            "performance_rating",
            "monthly_target",
        ]

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "employee_id": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
            "reporting_manager": forms.TextInput(attrs={"class": "form-control"}),
            "joining_date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "is_online": forms.CheckboxInput(),
            "performance_rating": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 5}),
            "monthly_target": forms.NumberInput(attrs={"class": "form-control"}),
        }


# ===== LEAD FORM =====
class LeadForm(forms.ModelForm):

    class Meta:
        model = Lead
        fields = ["staff", "name", "phone", "email", "status"]

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-control"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if phone and (not phone.isdigit() or len(phone) != 10):
            raise ValidationError("Phone must be 10 digits")

        return phone


# ===== LEAD ACTIVITY =====
class LeadActivityForm(forms.ModelForm):

    class Meta:
        model = LeadActivity
        fields = ["lead", "staff", "activity_type", "title", "description"]

        widgets = {
            "lead": forms.Select(attrs={"class": "form-control"}),
            "staff": forms.Select(attrs={"class": "form-control"}),
            "activity_type": forms.Select(attrs={"class": "form-control"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


# ===== ATTENDANCE FORM =====
class AttendanceForm(forms.ModelForm):

    class Meta:
        model = Attendance
        fields = ["staff", "date", "login_time", "logout_time", "break_minutes", "status"]

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "login_time": forms.DateTimeInput(attrs={"type": "datetime-local", "class": "form-control"}),
            "logout_time": forms.DateTimeInput(attrs={"type": "datetime-local", "class": "form-control"}),
            "break_minutes": forms.NumberInput(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-control"}),
        }

    def clean(self):
        cleaned_data = super().clean()

        login = cleaned_data.get("login_time")
        logout = cleaned_data.get("logout_time")

        if login and logout and logout < login:
            raise ValidationError("Logout time cannot be before login time")

        return cleaned_data


# ===== REVENUE FORM =====
class RevenueForm(forms.ModelForm):

    class Meta:
        model = Revenue
        fields = ["staff", "lead", "amount", "source", "notes"]

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),
            "lead": forms.Select(attrs={"class": "form-control"}),
            "amount": forms.NumberInput(attrs={"class": "form-control"}),
            "source": forms.TextInput(attrs={"class": "form-control"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def clean_amount(self):
        amount = self.cleaned_data.get("amount")

        if amount is not None and amount <= 0:
            raise ValidationError("Amount must be greater than 0")

        return amount


# ===== SKILL FORM ======
class SkillForm(forms.ModelForm):

    class Meta:
        model = Skill
        fields = ["staff", "skill_name"]

        widgets = {
            "staff": forms.Select(attrs={"class": "form-control"}),
            "skill_name": forms.TextInput(attrs={"class": "form-control"}),
        }