from django.shortcuts import render
from users.serializers import StudentSerializer,StudentRegisterSerializer,TutorRegisterSerializer, TutorSerializer
from rest_framework.viewsets import ModelViewSet
from users.models import StudentProfile, TutorProfile
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from tuition.models import Application,Tuition
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import RetrieveUpdateAPIView
from tuition.serializers import ApplicationSerializers,TuitionSerializers
from users.permissions import IsTutorOnly, IsStudentOnly, IsStudentOwnerOnly, IsTutorOwnerOnly
# Create your views here.

class StudentViewSet(RetrieveUpdateAPIView):
    serializer_class= StudentSerializer
    permission_classes= [IsStudentOwnerOnly]
  

    def get_object(self):
        return StudentProfile.objects.get(user=self.request.user)



class TutorViewSet(RetrieveUpdateAPIView):
    serializer_class=TutorSerializer
    permission_classes =  [IsTutorOwnerOnly]
    def get_object(self):
        return TutorProfile.objects.get(user=self.request.user)
    


class AppliedTuitionHistoryView(APIView):
    permission_classes =  [IsStudentOnly]
    def get(self, request):
        student = StudentProfile.objects.get(user=request.user) #student = request.user.studentprofile 
        applications =  Application.objects.filter(student=student)
        serializer = ApplicationSerializers(applications, many=True)
        
        return Response (serializer.data)
    


class PostedTuitionView(APIView):
    permission_classes= [IsTutorOnly]
    def get(self, request):
        tutor = TutorProfile.objects.get(user= request.user)
        tuition= Tuition.objects.filter(tutor=tutor)
        serializer= TuitionSerializers(tuition, many=True)
        return Response(serializer.data)


class StudentRegisterView(APIView):
    def post(self, request):
        serializer = StudentRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Student registered successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TutorRegisterView(APIView):
    def post(self, request):
        serializer = TutorRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Tutor registered successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    