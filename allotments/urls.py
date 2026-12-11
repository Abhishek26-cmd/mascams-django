from django.urls import path
from . import reports, views

urlpatterns = [
    path('', views.allotment_list, name='allotment_list'),
    path('run/', views.allotment_run, name='allotment_run'),
    path('clear/', views.allotment_clear, name='allotment_clear'),
    path('<int:pk>/delete/', views.allotment_delete, name='allotment_delete'),

    path('join/', reports.join_page, name='join_page'),
    path('rank/', reports.rank_table, name='rank_table'),
    path('join-report/', reports.join_report, name='join_report'),
    path('status-report/', reports.status_report, name='status_report'),
]
