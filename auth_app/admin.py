from django.contrib import admin
from .models import User


class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'date_joined']
    list_filter = ['username', 'email', 'date_joined']


admin.site.register(User, UserAdmin)
