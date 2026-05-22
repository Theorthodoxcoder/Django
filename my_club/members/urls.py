from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('members/', views.members, name='members'),
    path('testing/', views.testing, name='testing'),
    path('members/details/<slug:slug>/', views.details, name='details'),
]
