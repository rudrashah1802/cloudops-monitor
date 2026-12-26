from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('monitors/', views.monitor_list, name='monitor_list'),
    path('monitors/<int:monitor_id>/', views.monitor_detail, name='monitor_detail'),
    path('monitors/create/', views.create_monitor, name='create_monitor'),
    path('register/', views.register, name='register'),
    path('monitors/<int:monitor_id>/edit/',views.edit_monitor,name='edit_monitor'),
    path('monitors/<int:monitor_id>/delete/',views.delete_monitor,name='delete_monitor'),
]