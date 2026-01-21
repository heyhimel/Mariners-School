from django.contrib import admin
# from django.contrib.auth.models import User

# Register your models here.
# admin.site.register(User)
# admin.py

from .models import UserChatUsage


@admin.register(UserChatUsage)
class UserChatUsageAdmin(admin.ModelAdmin):
    list_display = ['user', 'daily_message_count', 'last_message_date', 'total_messages']
    list_filter = ['last_message_date']
    search_fields = ['user__username']
    readonly_fields = ['last_message_date']