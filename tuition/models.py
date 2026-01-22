from django.db import models
from users.models import StudentProfile, TutorProfile
# Create your models here.

class Tuition(models.Model):
    tutor = models.ForeignKey(TutorProfile, on_delete=models.CASCADE, related_name='posted_tuition')
    title = models.CharField(max_length=150)
    description = models.TextField()
    subject = models.CharField(max_length=100)
    class_level = models.CharField(max_length=50)
    schedule = models.CharField(max_length=100)
    fee= models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.tutor.user.full_name}"


class Application(models.Model):
    tuition = models.ForeignKey(Tuition, on_delete=models.CASCADE,related_name='applications')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE,related_name= 'applications')
    status_choice =(
        ('PENDING', 'pending'),
        ('ACCEPTED', 'accepted'),
        ('REJECTED', 'rejected'),
    )
    status = models.CharField(max_length=10, choices= status_choice, default='PENDING')
    applied_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.user.full_name}- {self.tuition.title} - {self.status}"
    



class Enrollment(models.Model):
    tuition= models.ForeignKey(Tuition, on_delete=models.CASCADE, related_name='enrollment')
    tutor = models.ForeignKey(TutorProfile, on_delete=models.CASCADE, related_name='tutor_enrollment')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='students_enrollment')
    class Meta:
        unique_together = ('tuition', 'student')

    def __str__(self):
        return f"{self.student.user.full_name}  enrolled in {self.tuition.title}"

