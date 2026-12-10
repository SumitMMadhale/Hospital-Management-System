
from django import forms
from .models import Patient
from .models import Billing
from .models import Staff
from .models import (
    Patient,
    Doctor,
    Department,
    Appointment,
    Prescription
)


class PatientForm(forms.ModelForm):

    class Meta:
        model = Patient

        fields = [
            'name',
            'age',
            'gender',
            'email',
            'phone',
            'address',
            'disease',
            'symptoms',
            'medical_history',
            'allergies',
            'diagnosis_date',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'disease': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter disease or cause'
            }),

            'symptoms': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter symptoms'
            }),

            'medical_history': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter previous medical history'
            }),

            'allergies': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Enter known allergies'
            }),

            'diagnosis_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }


from .models import Doctor


class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor

        fields = [
            'name',
            'specialization',
            'email',
            'phone',
            'department',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor name'
            }),

            'specialization': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter specialization'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'department': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


from .models import Department


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department

        fields = [
            'name',
            'description',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department description',
                'rows': 4
            }),
        }

from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'patient',
            'doctor',
            'appointment_date',
            'appointment_time',
            'status',
        ]

        widgets = {
            'patient': forms.Select(attrs={
                'class': 'form-control'
            }),

            'doctor': forms.Select(attrs={
                'class': 'form-control'
            }),

            'appointment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'appointment_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),

            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

class PrescriptionForm(forms.ModelForm):

    class Meta:
        model = Prescription

        fields = [
            'appointment',
            'medicines',
            'instructions',
        ]

        widgets = {
            'appointment': forms.Select(attrs={
                'class': 'form-control'
            }),

            'medicines': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter prescribed medicines'
            }),

            'instructions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter patient instructions'
            }),
        }

class BillingForm(forms.ModelForm):

    class Meta:
        model = Billing

        fields = [
            'patient',
            'appointment',
            'amount',
            'payment_status',
        ]

        widgets = {
            'patient': forms.Select(attrs={
                'class': 'form-control'
            }),

            'appointment': forms.Select(attrs={
                'class': 'form-control'
            }),

            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter billing amount',
                'step': '0.01'
            }),

            'payment_status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

class StaffForm(forms.ModelForm):

    class Meta:
        model = Staff

        fields = [
            'name',
            'email',
            'phone',
            'role',
            'salary',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter staff name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'role': forms.Select(attrs={
                'class': 'form-control'
            }),

            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter salary',
                'step': '0.01'
            }),
        }
