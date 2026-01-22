from rest_framework.permissions import BasePermission , SAFE_METHODS

class IsTutorOnly(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, 'is_tutor', False)

    
    

class IsTutorOwnerOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, 'is_tutor', False) and obj.user == request.user




class IsStudentOnly(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, 'is_student', False)



class IsStudentOwnerOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        return getattr(request.user, 'is_student', False) and obj.user == request.user
