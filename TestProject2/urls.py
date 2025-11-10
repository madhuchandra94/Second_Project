from django.urls import path
from . import views

urlpatterns = [
    path('signup/',views.signup_view , name = 'signup'),
    path('login/', views.LoginPageView, name = 'login'),
    path('adminpage/',views.AdminPageView, name='adminPage'),
    path('success/',views.SuccesPage, name='successPage'),
    path('activate/<int:id>/', views.ActivateUser, name = 'activate_user'),
    path('deactivate/<int:id>/', views.DeactivateUser, name = 'deactivate_user'),
    path('forgotpassword/',views.forgotpassword, name = 'forgot_password'),

]