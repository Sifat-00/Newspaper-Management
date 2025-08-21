from django.conf import settings
from .models import CustomUser
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.generics import RetrieveAPIView
from rest_framework import generics, status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from .serializers import UserRegister,UserProfile
from django.core.mail import send_mail
from rest_framework.views import APIView




class UserRegisterView(generics.CreateAPIView): 

    queryset = CustomUser.objects.all() 

    serializer_class = UserRegister 

    def create(self, request,*args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        verification_link = f"http://127.0.0.1:8000/api/users/verify/{user.id}/"
        send_mail(

            "Verify your account",
            f"Click this link to verify your account: {verification_link}",
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )


        return Response(
            {"message": "User registered successfully. Please verify your email."},
            status=status.HTTP_201_CREATED
        )

class VerifyEmailView(generics.GenericAPIView):


    def get(self, request,user_id):

        try:
            user = CustomUser.objects.get(id=user_id)


            user.is_active = True
            user.is_verified = True
            user.save()

            return Response({"message": "Account has verified successfully!"})
        
        except CustomUser.DoesNotExist:


            return Response({"error": "Invalid verification link"}, status=status.HTTP_400_BAD_REQUEST)
        



class UserProfileView(RetrieveAPIView):
    serializer_class = UserProfile


    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request):

        try:

            refresh_token = request.data["refresh"]

            token = RefreshToken(refresh_token)

            token.blacklist()
            return Response({"message": "Logout successful !!"})
        except Exception as e:

            return Response({"error": "Invalid token !!!"}, status=400)