"""
URL configuration for goldenhour_ms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from g_app.views import *
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

router=DefaultRouter()

router.register('categories', CategoryViewSet, basename='category')
router.register('locations', LocationViewSet, basename='location')
router.register('goldenhour', GoldenHourViewSet, basename='goldenhour')
router.register('notes', NotesViewSet, basename='notes')
router.register('gallery', GalleryViewSet, basename='gallery')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register', RegisterViewSet.as_view()),
    path('token', obtain_auth_token)
]+router.urls
