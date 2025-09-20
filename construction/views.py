

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from rest_framework import viewsets
from django.db.models import Q
import math
from .models import ConstructionSite, FloorPlan, CapturePoint, Panorama
from .serializers import (
    ConstructionSiteSerializer, 
    FloorPlanSerializer, 
    CapturePointSerializer, 
    PanoramaSerializer
)
from django_filters.rest_framework import DjangoFilterBackend


# Calculate distance between points
def calculate_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# Root view for the API
@method_decorator(csrf_exempt, name='dispatch')
class RootView(View):
    def get(self, request):
        return JsonResponse({
            'message': 'Virtual Tour API',
            'version': '1.0.0',
            'endpoints': {
                'sites': '/api/sites/',
                'floorplans': '/api/floorplans/',
                'capture-points': '/api/capture-points/',
                'panoramas': '/api/panoramas/',
                'navigation': '/api/navigation/<point_id>/',
                'admin': '/admin/'
            }
        })

# Navigation view
@method_decorator(csrf_exempt, name='dispatch')
class NavigationView(View):
    def get(self, request, point_id):
        try:
            current_point = CapturePoint.objects.get(id=point_id)
            floor_plan = current_point.floor_plan
            
            # Get all points on the same floor plan
            all_points = CapturePoint.objects.filter(floor_plan=floor_plan).exclude(id=point_id)
            
            # Calculate distances and directions
            navigation_data = []
            for point in all_points:
                distance = calculate_distance(
                    current_point.x_position, current_point.y_position,
                    point.x_position, point.y_position
                )
                
                # Calculate direction
                dx = point.x_position - current_point.x_position
                dy = point.y_position - current_point.y_position
                angle = math.degrees(math.atan2(dy, dx))
                
                if -45 <= angle < 45:
                    direction = 'right'
                elif 45 <= angle < 135:
                    direction = 'down'
                elif -135 <= angle < -45:
                    direction = 'up'
                else:
                    direction = 'left'
                
                navigation_data.append({
                    'id': point.id,
                    'name': point.name,
                    'distance': round(distance / 10, 1),  # Convert pixels to meters
                    'direction': direction,
                    'x': point.x_position,
                    'y': point.y_position
                })
            
            return JsonResponse({'navigation_points': navigation_data})
            
        except CapturePoint.DoesNotExist:
            return JsonResponse({'error': 'Point not found'}, status=404)

# API ViewSets
class ConstructionSiteViewSet(viewsets.ModelViewSet):
    queryset = ConstructionSite.objects.all()
    serializer_class = ConstructionSiteSerializer

class FloorPlanViewSet(viewsets.ModelViewSet):
    queryset = FloorPlan.objects.all()
    serializer_class = FloorPlanSerializer

class CapturePointViewSet(viewsets.ModelViewSet):
    queryset = CapturePoint.objects.all()
    serializer_class = CapturePointSerializer

class PanoramaViewSet(viewsets.ModelViewSet):
    queryset = Panorama.objects.all()
    serializer_class = PanoramaSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['capture_point']  # This will automatically filter by capture_point

    def get_queryset(self):
        queryset = Panorama.objects.all()
        capture_point_id = self.request.query_params.get('capture_point')
        
        if capture_point_id:
            try:
                # Filter by capture point ID
                queryset = queryset.filter(capture_point_id=int(capture_point_id))
            except (ValueError, TypeError):
                # Handle invalid capture_point parameter
                pass
                
        return queryset