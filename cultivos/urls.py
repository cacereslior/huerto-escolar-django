from django.urls import path

from . import views

app_name = 'cultivos'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('cultivos/', views.lista, name='lista'),
    path('cultivos/nuevo/', views.crear, name='crear'),
    path('cultivos/<int:pk>/', views.detalle, name='detalle'),
]
