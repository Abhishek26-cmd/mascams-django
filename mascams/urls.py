from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from applicants import views as applicant_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('courses/', include('courses.urls')),
    path('notification/', include('notificationsystem.urls')),
    path('applicants/', include('applicants.urls')),
    path('allotment/', include('allotments.urls')),
    path('register/', applicant_views.register, name='register'),
    path('register/success/', applicant_views.register_success, name='register_success'),
    path('', include('dashboard.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
