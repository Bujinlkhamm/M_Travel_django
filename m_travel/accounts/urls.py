from django.urls import path
from django.contrib.auth import views as auth_views
from .views import UserRegisterView, ProfileDetailView, profile_edit

urlpatterns = [
    # 1. Бүртгүүлэх
    path('register/', UserRegisterView.as_view(), name='register'),
    
    # 2. Нэвтрэх (Django-ийн бэлэн View)
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    
    # 3. Гарах (Django-ийн бэлэн View)
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    # 4. Профайл
    path('profile/<int:pk>/', ProfileDetailView.as_view(), name='profile_detail'),
    path('profile/edit/', profile_edit, name='profile_edit'),
]