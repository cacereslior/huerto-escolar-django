from django.contrib import admin
from django.urls import include, path

from cultivos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cuentas/registro/', views.registro, name='registro'),
    path('cuentas/', include('django.contrib.auth.urls')),
    path('', include('cultivos.urls')),
]
