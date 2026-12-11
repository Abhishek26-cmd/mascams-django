from django.urls import path
from . import views

urlpatterns = [
    path('', views.notification_list, name='notification_list'),
    path('<int:pk>/delete/', views.notification_delete, name='notification_delete'),
]
