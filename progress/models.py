from django.db import models
from tuition.models import Enrollment,Tuition
from users.models import StudentProfile

# Create your models here.
class Topic(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=150)
    description = models.TextField()
    is_completed= models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
    


class Assignment(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE,related_name='assignments')
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    submission_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
    

    def __str__(self):
        return f"{self.title} -- {self.enrollment.student.user.full_name}"

    


class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    submitted_file = models.FileField(upload_to='submissions/', blank=True, null=True)
    marks= models.FloatField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.user.full_name}  submit  {self.assignment.title}"
    


class Announcement(models.Model):
    enrollment= models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='announcements')
    title = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.title} ---- {self.created_at}"


class Review(models.Model):
    enrollment = models.ForeignKey( Enrollment, on_delete=models.CASCADE, related_name='reviews')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(default=5)
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.student.full_name} -> {self.comment} --->{self.rating}"
    