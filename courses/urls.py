from django.urls import path
from . import views

urlpatterns = [
    path('college/', views.college_list, name='college_list'),
    path('college/<int:pk>/delete/', views.college_delete, name='college_delete'),

    path('department/', views.department_list, name='department_list'),
    path('department/<int:pk>/delete/', views.department_delete, name='department_delete'),

    path('course/', views.course_list, name='course_list'),
    path('course/<int:pk>/delete/', views.course_delete, name='course_delete'),
]
