from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import UserRegisterView, VerifyEmailView,UserProfileView,LogoutView

urlpatterns = [
    path('register/',UserRegisterView.as_view(),name='register'),

    path('login/',TokenObtainPairView.as_view(), name='token-obtain'),
    path('refresh/',TokenRefreshView.as_view(), name='token-refresh'),

    path('verify/<int:user_id>/',VerifyEmailView.as_view(), name='verify'),

    
    path('logout/',LogoutView.as_view(), name='logout'),
    path('profile/',UserProfileView.as_view(), name='profile'),

]
