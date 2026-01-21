from django.db import models

# Create your models here.
# models.py
from django.contrib.auth.models import User
from django.utils import timezone


class UserChatUsage(models.Model):
    """Track user chat usage for rate limiting"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='chat_usage')
    daily_message_count = models.IntegerField(default=0)
    last_message_date = models.DateField(default=timezone.now)
    total_messages = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = 'User Chat Usage'
        verbose_name_plural = 'User Chat Usage'
    
    def __str__(self):
        return f"{self.user.username} - {self.daily_message_count} messages today"
    
    def reset_daily_count_if_needed(self):
        """Reset daily count if it's a new day"""
        today = timezone.now().date()
        if self.last_message_date < today:
            self.daily_message_count = 0
            self.last_message_date = today
            self.save()
    
    def can_send_message(self, daily_limit=50):
        """Check if user can send more messages"""
        self.reset_daily_count_if_needed()
        return self.daily_message_count < daily_limit
    
    def increment_usage(self):
        """Increment message counters"""
        self.reset_daily_count_if_needed()
        self.daily_message_count += 1
        self.total_messages += 1
        self.save()