from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    owner=models.ForeignKey(User, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    description=models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Location(models.Model):
    owner=models.ForeignKey(User, on_delete=models.CASCADE)
    category=models.ForeignKey(Category, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    country=models.CharField(max_length=100, default="India")
    latitude=models.FloatField()
    longitude=models.FloatField()
    description=models.TextField(blank=True)
    best_time=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class GoldenHour(models.Model):
    location=models.ForeignKey(Location, on_delete=models.CASCADE, related_name='gh')
    date=models.DateField()
    sunrise=models.TimeField()
    sunset=models.TimeField()
    morning_start=models.TimeField()
    morning_end=models.TimeField()
    evening_start=models.TimeField()
    evening_end=models.TimeField()
    notes=models.CharField(max_length=100)

    def __str__(self):
        return self.location

class Notes(models.Model):
    location=models.ForeignKey(Location, on_delete=models.CASCADE)
    notes=models.CharField(max_length=200)
    lighting_condition=models.CharField(max_length=100)
    crowd_level=models.CharField(max_length=100)
    recommended_equipments=models.CharField(max_length=200)


class Gallery(models.Model):
    owner=models.ForeignKey(User, on_delete=models.CASCADE)
    image=models.ImageField(upload_to="photographs")
    uploaded_on=models.DateTimeField(auto_now_add=True)
