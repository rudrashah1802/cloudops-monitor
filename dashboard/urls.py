from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('monitors/', views.monitor_list, name='monitor_list'),
    path('monitors/<int:monitor_id>/', views.monitor_detail, name='monitor_detail'),
]