from django.db import models
from django.utils import timezone

class ContactSubmission(models.Model):
    parent_name = models.CharField(max_length=100)
    student_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"{self.parent_name} - {self.student_name}"
    

#*********************************************************************************************
