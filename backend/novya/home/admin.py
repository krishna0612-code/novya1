# home/admin.py
from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'reason', 'created_at')
    list_filter = ('reason', 'created_at')
    search_fields = ('name', 'email', 'message')



#***************************************************************************************************88
# home/admin.py
from django.contrib import admin
from .models import FreeDemoRequest

@admin.register(FreeDemoRequest)
class FreeDemoRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'course', 'preferred_time', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('course', 'preferred_time', 'created_at')

