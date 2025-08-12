from django.contrib import admin
from .models import PasswordReset ,Student,School

admin.site.register(PasswordReset)
admin.site.register(School)
admin.site.register(Student)

