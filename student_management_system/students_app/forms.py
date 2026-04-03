from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'course']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address',
                'required': True,
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. +8801XXXXXXXXX',
                'required': True,
            }),
            'course': forms.Select(attrs={
                'class': 'form-control',
                'required': True,
            }),
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'phone': 'Phone Number',
            'course': 'Course / Department',
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 3:
            raise forms.ValidationError("Name must be at least 3 characters long.")
        if not all(c.isalpha() or c.isspace() for c in name):
            raise forms.ValidationError("Name should only contain letters and spaces.")
        return name

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        digits = phone.replace('+', '').replace('-', '').replace(' ', '')
        if not digits.isdigit():
            raise forms.ValidationError("Phone number must contain only digits, +, -, or spaces.")
        if len(digits) < 10 or len(digits) > 15:
            raise forms.ValidationError("Phone number must be between 10 and 15 digits.")
        return phone
