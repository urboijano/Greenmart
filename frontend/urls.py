from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/test/', views.api_test, name='api_test'),
]
