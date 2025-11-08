
#         return f"{self.parent.username} → {self.student.username}"


from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ("student", "Student"),
        ("parent", "Parent"),
        ("teacher", "Teacher"),
    ]

    # Extra fields
    phone = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")
    parent_email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
