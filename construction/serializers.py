

from rest_framework import serializers
from .models import ConstructionSite, FloorPlan, CapturePoint, Panorama

class ConstructionSiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionSite
        fields = '__all__'

class FloorPlanSerializer(serializers.ModelSerializer):
    site_name = serializers.CharField(source='site.name', read_only=True)
    
    class Meta:
        model = FloorPlan
        fields = '__all__'

class CapturePointSerializer(serializers.ModelSerializer):
    floor_plan_name = serializers.CharField(source='floor_plan.name', read_only=True)
    site_name = serializers.CharField(source='floor_plan.site.name', read_only=True)
    
    class Meta:
        model = CapturePoint
        fields = '__all__'

class PanoramaSerializer(serializers.ModelSerializer):
    capture_point_name = serializers.CharField(source='capture_point.name', read_only=True)
    floor_plan_name = serializers.CharField(source='capture_point.floor_plan.name', read_only=True)
    site_name = serializers.CharField(source='capture_point.floor_plan.site.name', read_only=True)
    
    class Meta:
        model = Panorama
        fields = '__all__'