from django.contrib import admin
from .models import Destination, Itinerary, TransportOption, HotelOption

class ItineraryInline(admin.TabularInline):
    model = Itinerary
    extra = 0
class TransportInline(admin.TabularInline):
    model = TransportOption
    extra = 0
class HotelInline(admin.TabularInline):
    model = HotelOption
    extra = 0

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "region", "activity", "status")
    list_filter = ("status", "region", "activity")
    search_fields = ("name", "summary")
    inlines = [ItineraryInline, TransportInline, HotelInline]
    actions = ["publish", "unpublish", "archive"]
    @admin.action(description="Publish selected")
    def publish(self, request, qs): qs.update(status="published")
    @admin.action(description="Unpublish (draft) selected")
    def unpublish(self, request, qs): qs.update(status="draft")
    @admin.action(description="Archive selected")
    def archive(self, request, qs): qs.update(status="archived")

@admin.register(Itinerary)
class ItineraryAdmin(admin.ModelAdmin):
    list_display = ("title", "destination", "days", "status")
    list_filter = ("status",)
