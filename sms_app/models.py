from django.db import models


class SMSLog(models.Model):
    recipient = models.CharField(max_length=20)
    message = models.TextField()
    status = models.CharField(max_length=30)
    provider_sid = models.CharField(max_length=64, blank=True, default='')
    error_message = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.recipient} - {self.status}"
