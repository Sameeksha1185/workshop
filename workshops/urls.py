from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('workshops/', views.workshop_list, name='workshop_list'),
    path('workshops/add/', views.workshop_create, name='workshop_create'),
    path('workshops/<int:pk>/', views.workshop_detail, name='workshop_detail'),
    path('workshops/<int:pk>/edit/', views.workshop_update, name='workshop_update'),
    path('workshops/<int:pk>/delete/', views.workshop_delete, name='workshop_delete'),
]
