from rest_framework import serializers
from tuition.models import Tuition,Enrollment,Application


class TuitionSerializers(serializers.ModelSerializer):
    tutor_name = serializers.CharField(source= 'tutor.user.full_name',read_only=True)
    class Meta:
        model = Tuition
        fields = ['id', 'tutor','tutor_name' ,'title', 'description', 'subject', 'class_level', 'fee', 'schedule','created_at']
        read_only_fields = ['created_at']

#for tutor accept/reject applications

class ApplicationStatusSerializers(serializers.ModelSerializer):
    class Meta :
        model = Application
        fields = ['status']
        read_only_fields = ['student', 'tuition', 'applied_at']


class ApplicationSerializers(serializers.ModelSerializer):  
    class Meta:
        model = Application
        fields=['id','tuition','student', 'status','applied_at']
        read_only_fields= ['tution', 'status', 'student', 'applied_at']



class EnrollmentSerializers(serializers.ModelSerializer):
    tutor_name= serializers.CharField(source= 'tutor.user.full_name', read_only =True)
    student_name = serializers.CharField(source= 'student.user.full_name', read_only =True)
    tuition_title = serializers.CharField(source= 'tuition.title', read_only = True)
    class Meta :
        model = Enrollment
        fields = ['id','tuition','tuition_title', 'tutor','tutor_name','student','student_name']
        