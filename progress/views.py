from rest_framework import viewsets
from .models import Topic, Assignment, Submission, Announcement, Review
from .serializers import TopicSerializers, AssignmentSerializers, SubmissionSerializers, AnnouncementSerializers, ReviewSerializers, StudentProgressSerializer
from progress.permissions import IsTutorOwnerOrEnrolledReadOnly, SubmissionPermission, ReviewPermission
from rest_framework.views import APIView
from tuition.models import Enrollment
from rest_framework import status
from rest_framework.response import Response

class TopicViewSet(viewsets.ModelViewSet):
    serializer_class = TopicSerializers
    permission_classes = [IsTutorOwnerOrEnrolledReadOnly]

    def get_queryset(self):
        user = self.request.user
        if user.is_tutor:
            return Topic.objects.filter(tuition__tutor=user.tutorprofile)
        return Topic.objects.none()
    
    def perform_create(self, serializer):
        serializer.save()



class AssignmentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsTutorOwnerOrEnrolledReadOnly]
    serializer_class = AssignmentSerializers
    def get_queryset(self):
        user = self.request.user
        if user.is_student:
            student = user.studentprofile
            return  Assignment.objects.filter(tuition__enrollment__student= student )
        elif user.is_tutor:
            return Assignment.objects.filter(tuition__tutor=user.tutorprofile)

        return Assignment.objects.none()
    def perform_create(self, serializer):
        serializer.save()



class SubmissionViewSet(viewsets.ModelViewSet):
    permission_classes = [SubmissionPermission]
    serializer_class = SubmissionSerializers
    def get_queryset(self):
        user = self.request.user
        if user.is_student:
            student = user.studentprofile
            return Submission.objects.filter(student=student)
        elif user.is_tutor:
            tutor = user.tutorprofile
            return Submission.objects.filter(assignment__tuition__tutor=tutor)
        return Submission.objects.none()
    
    def perform_create(self, serializer):
        serializer.save(student=self.request.user.studentprofile)


class StudentProgressView(APIView):
    permission_classes = [IsTutorOwnerOrEnrolledReadOnly]  

    def get(self, request, enrollment_id):
        user= self.request.user
        student_profile= user.studentprofile
        enrollment = Enrollment.objects.filter(id=enrollment_id,student = student_profile)

        if not enrollment:
            return Response({"error": "Enrollment not found"}, status=status.HTTP_404_NOT_FOUND)
        
        topics = enrollment.topics.all()
        assignments = enrollment.assignments.all()
        data= []
        for topic in topics :
            data.append({"topic_title":topic.title, "topic_completed":topic.is_completed,})
        
        for assignment in assignments:
            submission = Submission.objects.filter(student = student_profile, assignment=assignment).first()
            data.append({
                "assignment_title": assignment.title,
                "assignment_due": assignment.submission_date,
                "submitted": submission is not None,
                "marks": submission.marks if submission else None

            })
        return Response(data)
    



class AnnouncementViewSet(viewsets.ModelViewSet):
    permission_classes = [IsTutorOwnerOrEnrolledReadOnly]
    serializer_class = AnnouncementSerializers
    def get_queryset(self):
        user = self.request.user
        if user.is_tutor:
            return Announcement.objects.filter(enrollment__tutor=user.tutorprofile)
        elif user.is_student:
            return Announcement.objects.filter(enrollment__student=user.studentprofile)
        return Announcement.objects.none()     



class ReviewtViewSet(viewsets.ModelViewSet):
    permission_classes = [ReviewPermission]
    serializer_class = ReviewSerializers
    queryset= Review.objects.all()

    #for autocreate
    def perform_create(self, serializer):
        student = self.request.user.studentprofile
        enrollment = serializer.validated_data['enrollment']
        if not Enrollment.objects.filter(id= enrollment.id, student=student).exists():
            return Response({"error": "Enrollment not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer.save(student=student)
