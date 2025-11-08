from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from .models import ContactSubmission
from .serializers import ContactSubmissionSerializer

class ContactSubmissionViewSet(viewsets.ModelViewSet):
    queryset = ContactSubmission.objects.all()
    serializer_class = ContactSubmissionSerializer
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            # Save the submission
            submission = serializer.save()
            
            # Send email notification (optional)
            try:
                self.send_notification_email(submission)
            except Exception as e:
                # Log error but don't fail the request
                print(f"Email sending failed: {e}")
            
            return Response({
                'message': 'Contact form submitted successfully',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'message': 'Validation failed',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def send_notification_email(self, submission):
        subject = f"New Contact Form Submission - {submission.parent_name}"
        message = f"""
        New contact form submission received:
        
        Parent Name: {submission.parent_name}
        Student Name: {submission.student_name}
        Student ID: {submission.student_id}
        Phone: {submission.phone_number}
        Email: {submission.email}
        Message: {submission.message}
        
        Submitted at: {submission.submitted_at}
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],  # Add your admin email in settings
            fail_silently=False,
        )

#*********************************************************************************8
