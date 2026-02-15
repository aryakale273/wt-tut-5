from django.urls import path
from . import views

urlpatterns = [
    path('set/', views.set_preference),
    path('get/', views.get_preference),
]
