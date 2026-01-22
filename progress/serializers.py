from rest_framework import serializers
from progress.models import Topic, Announcement,Assignment,Submission, Review


class TopicSerializers(serializers.ModelSerializer):
    class Meta:
        model =Topic
        fields = ['id','enrollment', 'title','description','is_completed','completed_at']
        read_only_fields = ['is_completed','completed_at']



class AssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields =['id', 'enrollment', 'title', 'description', 'created_at','submission_date']
        read_only_fields =['created_at', 'submission_date']


class SubmissionSerializers(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.user.full_name', read_only = True)
    class Meta:
        model = Submission
        fields= ['id','assignment','student_name','submitted_file','marks', 'submitted_at']
        read_only_fields=['marks', 'submitted_at']


class AnnouncementSerializers(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields= ['id','enrollment','title','message', 'created_at']


class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields=['id','enrollment','student','tutor','rating' ,'comment','created_at']


class StudentProgressSerializer(serializers.Serializer):
    topic_title = serializers.CharField()
    topic_completed = serializers.BooleanField()
    assignment_title = serializers.CharField()
    assignment_due = serializers.DateTimeField()
    submitted = serializers.BooleanField()
    marks = serializers.FloatField( allow_null=True)
    