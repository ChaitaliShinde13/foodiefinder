from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('restaurant/<int:pk>/', views.restaurant_detail, name='restaurant_detail'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path('restaurants/', views.restaurant_list, name='restaurant_list'),
]
