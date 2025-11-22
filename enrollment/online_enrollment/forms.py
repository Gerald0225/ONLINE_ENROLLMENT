from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Contact, Course, Payment, Students, Subject


def apply_bootstrap(form, placeholders=None):
    for name, field in form.fields.items():
        field.widget.attrs['class'] = 'form-control'

        if placeholders and name in placeholders:
            field.widget.attrs['placeholder'] = placeholders[name]

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'student_id', 'email', 'phone_number', 'address']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        apply_bootstrap(self, {
            'name': 'Enter name',
            'student_id': 'Student ID',
            'email': 'Email address',
            'phone_number': 'Phone number',
            'address': 'Complete address',
        })

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_code', 'description', 'department', 'semester', 'course_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        apply_bootstrap(self, {
            'course_code': 'Course code',
            'description': 'Course description',
            'department': 'Department',
            'semester': 'Semester',
            'course_name': 'Course name',
        })

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['student_id', 'amount', 'payment_id', 'payment_date', 'payment_status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        apply_bootstrap(self, {
            'student_id': 'Student ID',
            'amount': 'Payment amount',
            'payment_id': 'Payment reference number',
            'payment_date': 'Payment date',
            'payment_status': 'Status of payment',
        })


class StudentsForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = ['name', 'student_id', 'lrn', 'email', 'address']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        apply_bootstrap(self, {
            'name': 'Student name',
            'student_id': 'Student ID number',
            'lrn': 'LRN number',
            'email': 'Email address',
            'address': 'Residential address',
        })


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['unit', 'subject_name', 'subject_code', 'description', 'time']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        apply_bootstrap(self, {
            'unit': 'Number of units',
            'subject_name': 'Subject name',
            'subject_code': 'Subject code',
            'description': 'Subject description',
            'time': 'Schedule time',
        })


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        }),
        label="Password"
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        }),
        label="Confirm Password"
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email'
            }),
        }
        help_texts = {
            'username': '',
            'email': '',
            'password': '',
        }

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password")
        p2 = cleaned_data.get("confirm_password")
        if p1 and p2 and p1 != p2:
            self.add_error('confirm_password', "Passwords do not match")
        return cleaned_data

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Username'
        }),
        label="Username"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Password'
        }),
        label="Password"
    )

    class Meta:
        model = User
        fields = ['username', 'password']
