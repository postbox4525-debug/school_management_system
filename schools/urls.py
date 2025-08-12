from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('register/', views.RegisterView, name='register'),
    path('login/', views.LoginView, name='login'),
    path('logout/', views.LogoutView, name='logout'),
    path('forgot-password/', views.ForgotPassword, name='forgot-password'),
    path('password-reset-sent/<str:reset_id>/',views.PasswordResetSent, name='password-reset-sent'),
    path('Reset-password/<str:reset_id>/',views.ResetPassword, name='reset-password'),
    path('add-school/',views.add_school,name='add-school'),
    path('schools/<int:school_id>/add-student/', views.add_student, name='add-student'),
    path('edit/<int:id>/',views.edit,name='edit'),
    path('delete/<int:id>/',views.delete_test,name='delete'),
    path('view-class/<int:id>/',views.view_class,name='view-class'),
    path('edit-student/<int:id>/',views.edit_student,name='edit-student'),
    path('delete-student/<int:id>/',views.delete_student,name='delete-student')
    
]
