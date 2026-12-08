from django.shortcuts import render
# from rest_framework import viewsets , status
from rest_framework.viewsets import ModelViewSet
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import *
from .serializers import *
from rest_framework.generics import CreateAPIView
# from rest_framework.response import Response

# Create your views here.
class RegisterViewSet(CreateAPIView):
    serializer_class=RegisterSerializer
    permission_classes=[AllowAny]


class LocationViewSet(ModelViewSet):
    queryset=Location.objects.all()
    serializer_class=LocationSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Location.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class CategoryViewSet(ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer

    # def get_queryset(self):
    #     return Category.objects.filter(owner=self.request.user)

    def perform_create(self, serializer): 
        serializer.save(owner=self.request.user)


class GoldenHourViewSet(ModelViewSet):
    queryset=GoldenHour.objects.all()
    serializer_class=GoldenHourSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

class NotesViewSet(ModelViewSet):
    queryset=Notes.objects.all()
    serializer_class=NotesSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

class GalleryViewSet(ModelViewSet):
    serializer_class=GallerySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Gallery.objects.all()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)