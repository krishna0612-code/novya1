# home/models.py
from django.db import models

class Contact(models.Model):
    REASON_CHOICES = [
        ('student-support', "Student Support"),
        ('parent-info', "Parent Info"),
        ('partnership', "Partnership"),
        ('career', "Career"),
        ('other', "Other"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    reason = models.CharField(max_length=50, choices=REASON_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
 


#************************************************************************************
# home/models.py
from django.db import models

class FreeDemoRequest(models.Model):
    COURSE_CHOICES = [
        ('mathematics', 'Mathematics'),
        ('science', 'Science'),
        ('english', 'English'),
        ('computer-science', 'Computer Science'),
        ('other', 'Other'),
    ]

    TIME_CHOICES = [
        ('morning', 'Morning'),
        ('afternoon', 'Afternoon'),
        ('evening', 'Evening'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=50, choices=COURSE_CHOICES)
    preferred_time = models.CharField(max_length=20, choices=TIME_CHOICES)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course} ({self.phone})"
