from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('usertype/', views.usertype_list, name='usertype_list'),
    path('usertype/<int:pk>/delete/', views.usertype_delete, name='usertype_delete'),

    path('user/', views.user_list, name='user_list'),
    path('user/<int:pk>/delete/', views.user_delete, name='user_delete'),
]
