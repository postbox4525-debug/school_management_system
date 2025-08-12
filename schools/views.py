from django.shortcuts import render ,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib import messages 
from django.conf import settings
from django.core.mail import EmailMessage
from django.utils import timezone
from django.urls import reverse
from .models import Student,School,PasswordReset
from .forms import SchoolForm,StudentForm


@login_required 
def Home(request):
    return render(request,'schools/index.html')

def RegisterView(request):
    
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
         
        user_data_has_error = False
        
        if User.objects.filter(username=username).exists():
            user_data_has_error = True
            messages.error(request,"User name already exists")
            
        if User.objects.filter(email=email).exists():
            user_data_has_error = True
            messages.error(request,"Email already exists")    
           
        if len(password) < 5:
            user_data_has_error = True
            messages.error(request,"Message must be at least 5 characters") 
            
        if user_data_has_error:
            return redirect('register')  
        else:
            new_user =User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username,
                password=password,
            ) 
            messages.success(request,'Account created.Login now')
            return redirect('login')
                            
    return render(request,'schools/register.html')

@never_cache
def LoginView(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password") 
        user = authenticate(request,username=username,password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
            return redirect('login')
             
    return render(request,'schools/login.html')


def LogoutView(request):
    
    logout(request)
    
    return redirect('login')

def ForgotPassword(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        
        try:
            user = User.objects.get(email=email) 
            new_password_reset = PasswordReset(user=user)
            new_password_reset.save()
            
            password_reset_url = reverse('reset-password', kwargs={'reset_id': new_password_reset.reset_id})
            
            full_password_reset_url = f'{request.scheme}://{request.get_host()}{password_reset_url}'
            
            email_body = f'Reset your password using the link below:\n\n\n{full_password_reset_url}'
            
                
            email_message = EmailMessage(
                'Reset your password', # email subject
                email_body,
                settings.EMAIL_HOST_USER, # email sender
                [email] # email  receiver 
            )
            
            email_message.fail_silently = True
            email_message.send()
            return redirect('password-reset-sent',reset_id=new_password_reset.reset_id)
  
        except User.DoesNotExist:
            messages.error(request, f"No user with email '{email}' found")
            return redirect('forgot-password')
    
    return render(request, 'schools/forgot_password.html')

def PasswordResetSent(request, reset_id):
    if PasswordReset.objects.filter(reset_id=reset_id).exists():
        return render(request, 'schools/password_reset_sent.html')
    else:
        messages.error(request,'Invalid rest id')
        return redirect (ForgotPassword)

def ResetPassword(request, reset_id):
    
        try:
            password_reset_id = PasswordReset.objects.get(reset_id=reset_id)
            
            if request.method == 'POST':

                password = request.POST.get('password')
                confirm_password = request.POST.get('confirm_password')
                passwords_have_error = False
                
                if password != confirm_password:
                    passwords_have_error = True
                    messages.error(request, 'Passwords do not match')
                    
                if len(password) < 5:
                    passwords_have_error = True
                    messages.error(request, 'Password must be at least 5 characters long')
                    
                expiration_time = password_reset_id.created_when + timezone.timedelta(minutes=10)
                
                if timezone.now() > expiration_time:
                    passwords_have_error = True
                    messages.error(request, 'Reset link has expired')
                     
                    reset_id.delete()

                  
                if not passwords_have_error:
                    user = reset_id.user
                    user.set_password(password)
                    user.save()    
                    reset_id.delete()
                    messages.success(request, 'Password reset. Proceed to login')
                    return redirect('login')
                else:
                    return redirect('reset-password', reset_id=reset_id)

        except PasswordReset.DoesNotExist:
            
            messages.error(request, 'Invalid reset id')
            return redirect('forgot-password')
        
        return render(request,'schools/reset_password.html') 
    
@login_required     
def index(request):
    schools = School.objects.all()
    return render(request,'schools/index.html',{'schools':schools})


@login_required 
def add_school(request):
    if request.method == 'POST':
        form = SchoolForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else :
            form = SchoolForm()
        return render(request,'schools/add_schools.html',{'form':form})
    form = SchoolForm()
    return render(request,'schools/add_schools.html',{'form':form})
    
@login_required     
def add_student(request, school_id):
    school = School.objects.get(pk=school_id)
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.school = school
            student.save()
            return redirect('view-class', id=school.id)
    else:
        form = StudentForm()
    return render(request, 'schools/add_students.html', {'form': form, 'school': school})



def edit(request, id):
    school = School.objects.get(pk=id)  
    
    if request.method == 'POST':
        form = SchoolForm(request.POST, instance=school)
        if form.is_valid():
            form.save()
            return render(request, 'schools/edit.html', {
                'form': form,
                'success': True
            })
        else:
            return render(request, 'schools/edit.html', {
                'form': form,
                'success': False
            })
    else:
        form = SchoolForm(instance=school)
    
    return render(request, 'schools/edit.html', {'form': form})
        
def delete_test(request,id):
    school = School.objects.filter(pk=id).first()
    school.delete()
    return redirect('home')

@login_required 
def view_class(request, id):
    school = School.objects.get(pk=id) 
    students = Student.objects.filter(school=school)
    return render(request, 'schools/view_class.html', {
        'students': students,
        'name': school.name,
        'school': school  
    })



def edit_student(request,id):
    student = Student.objects.get(pk=id)
    pk=student.school.pk
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return render(request, 'schools/edit_student.html', {
                'form': form,
                'success': True,
                'id':pk
            })
        else:
            return render(request, 'schools/edit_student.html', {
                'form': form,
                'success': False
            })
    form = StudentForm(instance=student) 
    return render(request, 'schools/edit_student.html', {'form': form,})


def delete_student(request,id):
    student = Student.objects.filter(pk=id).first()
    school_id = student.school.pk
    if student:
        student.delete()
    return redirect('view-class', id=school_id)
    
    
  