from django.db import models

STATUS = [("draft", "Draft"), ("published", "Published"), ("archived", "Archived")]

class Destination(models.Model):
    name = models.CharField(max_length=120)
    region = models.CharField(max_length=80)
    activity = models.CharField(max_length=80, help_text="e.g. Trekking, Culture, Wildlife")
    summary = models.CharField(max_length=250)
    description = models.TextField()
    best_season = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default="draft")
    created = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["name"]
    def __str__(self):
        return self.name

class Itinerary(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="itineraries")
    title = models.CharField(max_length=150)
    days = models.PositiveIntegerField()
    plan = models.TextField(help_text="Day-by-day plan")
    status = models.CharField(max_length=10, choices=STATUS, default="draft")
    class Meta:
        verbose_name_plural = "itineraries"
    def __str__(self):
        return self.title

class TransportOption(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="transport")
    mode = models.CharField(max_length=60)
    schedule = models.CharField(max_length=150)
    available = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.mode} → {self.destination}"

class HotelOption(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="hotels")
    name = models.CharField(max_length=120)
    price_range = models.CharField(max_length=60)
    rooms_available = models.BooleanField(default=True)
    details = models.TextField(blank=True)
    def __str__(self):
        return self.name
