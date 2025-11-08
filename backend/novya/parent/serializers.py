from rest_framework import serializers
from .models import ContactSubmission

class ContactSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmission
        fields = '__all__'
    
    def validate_phone_number(self, value):
        if not value.startswith(('6', '7', '8', '9')):
            raise serializers.ValidationError("Phone number must start with 6,7,8, or 9")
        if len(value) != 10:
            raise serializers.ValidationError("Phone number must be 10 digits")
        if not value.isdigit():
            raise serializers.ValidationError("Phone number must contain only digits")
        return value
    
    def validate_parent_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Parent name must be at least 2 characters long")
        if not all(c.isalpha() or c in " -'" for c in value):
            raise serializers.ValidationError("Parent name can only contain letters, spaces, hyphens, and apostrophes")
        return value.strip()
    
    def validate_student_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Student name must be at least 2 characters long")
        if not all(c.isalpha() or c in " -'" for c in value):
            raise serializers.ValidationError("Student name can only contain letters, spaces, hyphens, and apostrophes")
        return value.strip()
    
    def validate_student_id(self, value):
        if not value.isalnum():
            raise serializers.ValidationError("Student ID must contain only letters and numbers")
        return value
    
#*************************************************************************

