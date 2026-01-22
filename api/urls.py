from users.views import StudentViewSet, TutorViewSet
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from tuition.views import TuitionViewSet, ApplicationViewSet, EnrollmentViewSet
from progress.views import StudentProgressView



router = DefaultRouter()
router.register('tuition', TuitionViewSet)
router.register('application', ApplicationViewSet)
router.register('enrollment', EnrollmentViewSet)

urlpatterns = [
    path('',include(router.urls)),
      path('progress/<int:enrollment_id>/', StudentProgressView.as_view(), name='student-progress'),
   
]