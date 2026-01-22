from rest_framework.permissions import BasePermission, SAFE_METHODS
from tuition.models import Enrollment



class IsTutorOwnerOrEnrolledReadOnly(BasePermission):
    """
    - Tutor  can create/edit/delete
    - Enrolled students can read
    - Others no access
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        # Read-only for enrolled student or tutor
        if request.method in SAFE_METHODS:
            if hasattr(user, 'studentprofile'):
                return obj.enrollment.student == user.studentprofile
            if hasattr(user, 'tutorprofile'):
                return obj.tutor == user.tutorprofile
            return False
        # Write access only for tutor owner
        return hasattr(user, 'tutorprofile') and obj.tutor == user.tutorprofile


class SubmissionPermission(BasePermission):
    """
    - Students can create their submissions
    - Tutors can view submissions of their tuition
    """
    def has_object_permission(self, request, view, obj):
        user = request.user
        # Read-only for student (own submissions) and tutor (their tuition submissions)
        if request.method in SAFE_METHODS:
            if hasattr(user, 'studentprofile'):
                return obj.student == user.studentprofile
            if hasattr(user, 'tutorprofile'):
                return obj.assignment.enrollment.tutor == user.tutorprofile
            return False
        # Create/update only for student
        return hasattr(user, 'studentprofile') and obj.student == user.studentprofile


class ReviewPermission(BasePermission):
    """
    - Any authenticated user can read
    - Only enrolled students can create/edit/delete
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True  # any authenticated user can read
        # Only the student who owns the review can edit/delete
        return obj.student == request.user.studentprofile

    def has_create_permission(self, request):
        student = request.user.studentprofile
        enrollment = request.data.get('enrollment')
        if Enrollment.objects.filter(id=enrollment, student=student).exists():
            return True
        return False
    
