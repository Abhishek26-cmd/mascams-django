from django.contrib import admin
from .models import College, Department, Course


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ('collegeid', 'collegename', 'affiliationnumber', 'phonenumber')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('departmentid', 'departmentname', 'college')
    list_filter = ('college',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('courseid', 'coursename', 'department', 'noofseats', 'managementseats', 'vipseats')
    list_filter = ('department',)
