from django.contrib import admin
from .models import Allotment


@admin.register(Allotment)
class AllotmentAdmin(admin.ModelAdmin):
    list_display = (
        'allotmentid', 'applicant', 'course', 'status',
        'dateofallotment', 'dateofjoin',
    )
    list_filter = ('status', 'course')
