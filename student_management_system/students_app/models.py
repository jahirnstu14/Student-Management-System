from django.db import models


COURSE_CHOICES = [
    ('CSE', 'Computer Science & Engineering'),
    ('EEE', 'Electrical & Electronic Engineering'),
    ('BBA', 'Business Administration'),
    ('ENG', 'English Literature'),
    ('MED', 'Medical Science'),
    ('LAW', 'Law'),
    ('ARC', 'Architecture'),
    ('PHY', 'Physics'),
    ('CHM', 'Chemistry'),
    ('MTH', 'Mathematics'),
]


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=10, choices=COURSE_CHOICES)
    enrollment_date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.get_course_display()})"

    def get_course_full_name(self):
        return dict(COURSE_CHOICES).get(self.course, self.course)
