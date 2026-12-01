from django.db import models
from destinations.models import Destination

class Inquiry(models.Model):
    STATUS = [("new", "New"), ("in_progress", "In Progress"), ("responded", "Responded"), ("closed", "Closed")]
    name = models.CharField(max_length=100)
    email = models.EmailField()
    destination = models.ForeignKey(Destination, null=True, blank=True, on_delete=models.SET_NULL)
    message = models.TextField()
    status = models.CharField(max_length=12, choices=STATUS, default="new")
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-created"]
        verbose_name_plural = "inquiries"
    def __str__(self):
        return f"{self.name} ({self.get_status_display()})"
