from django.db import models
from django.contrib.auth.models import User

class Contact(models.Model):
    email = models.CharField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.student_id})"


class Course(models.Model):
    course_code = models.CharField(max_length=20, unique=True)
    description = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    semester = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.description} ({self.department})"

class Payment(models.Model):
    student_id = models.CharField(max_length=20)
    amount = models.CharField(max_length=20)
    payment_id = models.CharField(max_length=20, unique=True)
    payment_date = models.CharField(max_length=20)
    payment_status = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.payment_id} ({self.payment_status})"

class Students(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, null=True, blank=True
    )
    name = models.CharField(max_length=200)
    student_id = models.CharField(max_length=100)
    lrn = models.CharField(max_length=50, unique=True)
    email = models.EmailField()
    address = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

class Subject(models.Model):
    unit = models.CharField(max_length=100)
    subject_name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    time = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.subject_name} ({self.subject_code})"
