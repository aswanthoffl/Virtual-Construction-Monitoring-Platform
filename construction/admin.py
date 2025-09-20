

from django.contrib import admin
from django.utils.html import format_html
from .models import ConstructionSite, FloorPlan, CapturePoint, Panorama

@admin.register(ConstructionSite)
class ConstructionSiteAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'address']
    readonly_fields = ['created_at']

@admin.register(FloorPlan)
class FloorPlanAdmin(admin.ModelAdmin):
    list_display = ['site', 'name', 'level', 'image_preview']
    list_filter = ['site', 'level']
    search_fields = ['name', 'site__name']
    readonly_fields = ['created_at', 'image_preview']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" height="50" />', obj.image.url)
        return "No image"
    image_preview.short_description = 'Preview'

@admin.register(CapturePoint)
class CapturePointAdmin(admin.ModelAdmin):
    list_display = ['name', 'floor_plan', 'x_position', 'y_position', 'created_at']
    list_filter = ['floor_plan', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at']

@admin.register(Panorama)
class PanoramaAdmin(admin.ModelAdmin):
    list_display = ['capture_point', 'status', 'image_preview', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['capture_point__name']
    readonly_fields = ['created_at', 'updated_at', 'image_preview', 'status', 'processing_log']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" height="50" />', obj.image.url)
        return "No image"
    image_preview.short_description = 'Preview'