from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('album/<int:pk>/', views.album_detail, name='album_detail'),
    path('album/add/', views.album_create, name='album_create'),
]