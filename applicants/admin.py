from django.contrib import admin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'applicantid', 'applicantname', 'percentage', 'eligible',
        'firstoption', 'secondoption', 'thirdoption',
    )
    list_filter = ('eligible', 'gender', 'religion')
    search_fields = ('applicantname', 'email', 'mobileno')
