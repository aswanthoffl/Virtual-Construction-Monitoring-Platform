
from django.db import models
import math

class ConstructionSite(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    latitude = models.FloatField(default=0.0)
    longitude = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name

class FloorPlan(models.Model):
    site = models.ForeignKey(ConstructionSite, on_delete=models.CASCADE, related_name='floor_plans')
    name = models.CharField(max_length=255)
    level = models.IntegerField(default=0)
    image = models.ImageField(upload_to='floor_plans/')
    width_meters = models.FloatField(default=100.0)
    height_meters = models.FloatField(default=100.0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['level', 'name']
    
    def __str__(self):
        return f"{self.site.name} - {self.name}"

class CapturePoint(models.Model):
    floor_plan = models.ForeignKey(FloorPlan, on_delete=models.CASCADE, related_name='capture_points')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    x_position = models.IntegerField(default=0)
    y_position = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name



class Panorama(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    capture_point = models.OneToOneField(CapturePoint, on_delete=models.CASCADE, related_name='panorama')
    image = models.ImageField(upload_to='panoramas/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    processing_log = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Panorama at {self.capture_point.name}"