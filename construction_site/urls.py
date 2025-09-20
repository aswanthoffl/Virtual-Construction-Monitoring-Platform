"""
URL configuration for construction_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from construction import views
from django.conf import settings
from django.conf.urls.static import static  # Add this import

router = DefaultRouter()
router.register(r'sites', views.ConstructionSiteViewSet)
router.register(r'floorplans', views.FloorPlanViewSet)
router.register(r'capture-points', views.CapturePointViewSet)
router.register(r'panoramas', views.PanoramaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.RootView.as_view(), name='root'),
    path('api/', include(router.urls)),
    path('api/navigation/<int:point_id>/', views.NavigationView.as_view(), name='navigation'),
]

# Add this to serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)