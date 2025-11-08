# home/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact_submit, name='contact_submit'),
    path('free-demo/', views.free_demo_submit, name='free_demo_submit'),
]
