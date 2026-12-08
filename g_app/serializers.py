from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["id", "username", "password", "email"]
        read_only_fields=["id"]

    def create(self, validated_data):  
        return User.objects.create_user(**validated_data)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__'
        read_only_fields=['owner']

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Location
        fields='__all__'
        read_only_fields=['owner', 'created_at']

class GoldenHourSerializer(serializers.ModelSerializer):
    class Meta:
        model=GoldenHour
        fields='__all__'
        read_only_fields=['owner']

class NotesSerializer(serializers.ModelSerializer):
    class Meta:
        model=Notes
        fields='__all__'


class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model=Gallery
        fields='__all__'
        read_only_fields=['id', 'owner', 'uploaded_on']