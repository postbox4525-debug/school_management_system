from django import forms
from .models import Student,School

class StudentForm(forms.ModelForm):
    
    class Meta:
        model = Student
        fields =['school','student_number','first_name','last_name','email','course']
        labels ={
            'student_number':'Student Number',
            'first_name':'First Name',
            'last_name':'last Name',
            'email':'Email',
            'course':'Course'
            
        }
        widgets ={
            'school': forms.Select(attrs={'class': 'form-control'}),
            'student_number': forms.NumberInput(attrs={'class': 'form-control'}),
            'first_name':forms.TextInput(attrs={'class': 'form-control'}),
            'last_name':forms.TextInput(attrs={'class': 'form-control'}),
            'email':forms.EmailInput(attrs={'class': 'form-control'}),
            'course':forms.TextInput(attrs={'class': 'form-control'}),
        }
        
class SchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields =['name','location']
        labels ={
            'name':'Name',
            'location':'Locations'
        }
        widgets={
            'name':forms.TextInput(attrs={'class': 'form-control'}),
            'location':forms.TextInput(attrs={'class': 'form-control'}),
        }