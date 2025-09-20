from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'sites', views.ConstructionSiteViewSet)
router.register(r'floorplans', views.FloorPlanViewSet)
router.register(r'capture-points', views.CapturePointViewSet)
router.register(r'panoramas', views.PanoramaViewSet)

urlpatterns = [
    path('', views.RootView.as_view(), name='root'),
    path('api/', include(router.urls)),
    path('api/navigation/<int:point_id>/', views.NavigationView.as_view(), name='navigation'),
]