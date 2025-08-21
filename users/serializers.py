from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import CustomUser


class UserRegister(serializers.ModelSerializer) :
    password2 = serializers.CharField()

    class Meta :
        model = CustomUser
        fields = ['username', 'email', 'password', 'password2', 'role']

    

    def validate(self,data):


        if data['password']!= data['password2']:

            raise serializers.ValidationError("Password did not match !!")
        
        return data
    
    def create(self, validated_data):

        validated_data.pop('password2')

        password = validated_data.pop('password')

        user = CustomUser(**validated_data)

        user.set_password(password)
        
        user.is_active = False
        user.save()
        return user
    

class UserProfile(serializers.ModelSerializer):
    class Meta:

        model = CustomUser
        fields = ['id','username','email', 'role', 'is_verified']

