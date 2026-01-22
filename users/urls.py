from users.views import StudentViewSet, TutorViewSet
from django.contrib import admin
from django.urls import path, include



urlpatterns = [
    path('student/profile/', StudentViewSet.as_view(), name='student-profile'),
    path('tutor/profile/', TutorViewSet.as_view(), name='tutor-profile'),
]
