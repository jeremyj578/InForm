from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model for teachers/admins
class User(AbstractUser):
    ROLE_CHOICES = (
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='teacher')
    school = models.CharField(max_length=255, blank=True)
    # email, password, name, etc. are inherited from AbstractUser

class Class(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=50)
    academic_year = models.CharField(max_length=20)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='classes')
    is_archived = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=50)
    class_group = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='students')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Assessment(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    class_group = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='assessments')
    total_marks = models.PositiveIntegerField()
    topic_tags = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Mark(models.Model):
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='marks')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    marks_obtained = models.PositiveIntegerField()
    entered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Benchmark(models.Model):
    TYPE_CHOICES = (
        ('LA', 'Local Authority'),
        ('National', 'National'),
    )
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    subject = models.CharField(max_length=50)
    academic_year = models.CharField(max_length=20)
    assessment_name = models.CharField(max_length=100)
    average_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class AuditLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
