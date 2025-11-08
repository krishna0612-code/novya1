# from django.urls import path
# from . import views

# urlpatterns = [
#     path('student/profile/', views.ContactSubmissionViewSet.as_view()),
#     path("parent/children/", views.ParentChildrenListView.as_view(), name="parent-children"),
# ]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# ✅ Create a router for your ViewSets
router = DefaultRouter()
router.register(r'contact-submissions', views.ContactSubmissionViewSet, basename='contact-submission')

urlpatterns = [
    # ✅ Include all your viewsets
    path('', include(router.urls)),

   
]
