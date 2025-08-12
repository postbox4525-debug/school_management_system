from django.db import models
from django.contrib.auth.models import User
import uuid

class PasswordReset(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reset_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    created_when = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Password reset for {self.user.username} at {self.created_when}"
    
class School(models.Model):
    name =models.CharField(max_length=100)
    location =models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
class Student(models.Model):
    school =models.ForeignKey(School, on_delete=models.CASCADE)
    student_number =models.PositiveIntegerField(unique=True)
    first_name =models.CharField(max_length=50)
    last_name =models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    course =models.CharField(max_length=50)
    
    
    def __str__(self):
        return f"{self.first_name}{self.last_name}"
    
    