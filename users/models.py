from django.db import models
from django.contrib.auth.models import AbstractUser
from users.managers import CustomUserManager
from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your models here.


class CustomUser(AbstractUser):
    username= None
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(max_length=100, blank=True, null=True)
    is_student = models.BooleanField(default=False)
    is_tutor = models.BooleanField(default=False)
    joined_at = models.DateTimeField(auto_now_add=True)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    USERNAME_FIELD= 'email'
    REQUIRED_FIELDS = []

    objects=CustomUserManager()

    def __str__(self):
        return self.email
    

class StudentProfile(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='studentprofile')
    class_level = models.CharField(max_length=50)

    def __str__(self):
        return self.user.email
    

class TutorProfile(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='tutorprofile')
    subjects = models.CharField(max_length=150)

    def __str__(self):
        return self.user.email




@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created:
        if instance.is_student:
            StudentProfile.objects.create(user=instance)
        if instance.is_tutor:
            TutorProfile.objects.create(user=instance)
