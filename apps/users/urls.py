from django.urls import path
from django.contrib.auth.forms import SetPasswordForm
from django.contrib.auth.views import (
    PasswordChangeDoneView, PasswordResetCompleteView, 
    PasswordResetConfirmView, PasswordResetView, PasswordResetDoneView 
)
from apps.users.views import (
    RegisterView, LoginView, LogoutView, ProfileView, MyPasswordChangeView
)

# APP_NAME O'CHIRILDI!

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/<int:pk>/', ProfileView.as_view(), name='profile'),
    
    path('password-reset/', PasswordResetView.as_view(), name='password_reset'),
    
    path('password-reset/done/', PasswordResetDoneView.as_view(), name='password_reset_done'),
        
    path('password-reset-confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(),
         name='password_reset_confirm'),
    
    path('password-reset-complete/', PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    
    path('password-change/', MyPasswordChangeView.as_view(), name='password_change'),
    path('password-change/done/', PasswordChangeDoneView.as_view(), name='password_change_done'),
]