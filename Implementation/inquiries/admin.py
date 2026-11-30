from django.contrib import admin
from .models import Inquiry

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "destination", "status", "created")
    list_filter = ("status",)
    list_editable = ("status",)
    search_fields = ("name", "email", "message")
    readonly_fields = ("created",)
