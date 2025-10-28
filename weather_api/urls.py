from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Vista simple de bienvenida
def home(request):
    return JsonResponse({
        "message": "Bienvenido a la API de Clima",
        "endpoints": {
            "temperaturas": "/api/temperatures/",
            "registro": "/api/register/",
            "login": "/api/login/"
        },
        "status": "API funcionando correctamente "
    })

# Configuración de Swagger
schema_view = get_schema_view(
    openapi.Info(
        title="Weather API",
        default_version='v1',
        description="API para gestionar temperaturas de diferentes ciudades",
        terms_of_service="https://www.example.com/terms/",
        contact=openapi.Contact(email="luis@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include('temperatures.urls')),
    
    # Documentación automática
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
