from django.shortcuts import render
from tuition.serializers import ApplicationSerializers, TuitionSerializers,EnrollmentSerializers
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from tuition.models import Tuition, Application,Enrollment
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsStudentOnly,IsStudentOwnerOnly, IsTutorOnly, IsTutorOwnerOnly
# Create your views here.


class TuitionViewSet(ModelViewSet):
    serializer_class= TuitionSerializers
    queryset = Tuition.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['class_level', 'subject', 'tutor']
    search_fields = ['tutor__user__full_name', 'title']
    permission_classes= [IsAuthenticated]
    




class ApplicationViewSet(ModelViewSet):
    serializer_class= ApplicationSerializers
    queryset= Application.objects.all()

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated(), IsStudentOnly()]  # ✅ only student can apply
        return [IsAuthenticated(), IsTutorOnly()] 
   
    def perform_create(self, serializer):
        user = self.request.user

        serializer.save(
            student=user.studentprofile
        )

    #tutor to accept / reject action
    @action(detail= True, methods=['post'], permission_classes=[IsTutorOwnerOnly])
    def change_status(self, request, pk=None):
        application = get_object_or_404(Application,pk=pk)
        # Only tutor of this tuition can change
        if application.tuition.tutor != request.user.tutorprofile:
            return Response({"error": "Not allowed"}, status=status.HTTP_403_FORBIDDEN)
        
        status_value = request.data.get('status')
        if status_value not in ['ACCEPTED', 'REJECTED']:
            return Response({"error": "Invalid status"},status=status.HTTP_400_BAD_REQUEST )

        application.status = status_value
        application.save()

        if status_value== 'ACCEPTED':
            Enrollment.objects.get_or_create(tuition= application.tuition, student=application.student, tutor= application.tuition.tutor)
            return Response({"status": application.status}, status=status.HTTP_200_OK)
        
        




class EnrollmentViewSet(ModelViewSet):
    serializer_class= EnrollmentSerializers
    queryset= Enrollment.objects.all()
    def get_permissions(self):
        if self.request.user.is_tutor:
            return [IsTutorOwnerOnly()]
        if self.request.user.is_student:
            return [IsStudentOwnerOnly()]
        return []