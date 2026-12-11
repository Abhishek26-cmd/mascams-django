from django.urls import path
from . import views

urlpatterns = [
    path('application/', views.application_list, name='application_list'),
    path('application/<int:pk>/delete/', views.application_delete, name='application_delete'),
]
