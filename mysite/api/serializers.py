# =========================
# Import Models
# =========================
from .models import Student
from django.contrib.auth.models import User

# =========================
# Import DRF Serializers
# =========================
from rest_framework import serializers


# =========================
# Student Serializer
# Convert Student Model ↔ JSON
# =========================
class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


# =========================
# User Registration Serializer
# Create New Users Securely
# =========================
class RegiseterSerializers(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['username', 'password']

    # =========================
    # Custom User Creation
    # Hash Password Before Saving
    # =========================
    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )