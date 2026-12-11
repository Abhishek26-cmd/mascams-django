from django.contrib import admin
from .models import UserType, User


@admin.register(UserType)
class UserTypeAdmin(admin.ModelAdmin):
    list_display = ('usertypeid', 'usertypename')


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('userid', 'username', 'usertype', 'approval')
    list_filter = ('usertype', 'approval')
