from django.contrib import admin
from .models import ContactSubmission

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('parent_name', 'student_name', 'student_id', 'phone_number', 'email', 'submitted_at')
    list_filter = ('submitted_at',)
    search_fields = ('parent_name', 'student_name', 'student_id', 'email', 'phone_number')
    readonly_fields = ('submitted_at',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('parent_name', 'student_name', 'student_id')
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'email')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Metadata', {
            'fields': ('submitted_at',),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        return False  # Prevent adding submissions manually in admin
    
    def has_change_permission(self, request, obj=None):
        return False  # Prevent editing submissions in admin
    
#*******************************************