from django.core.management.base import BaseCommand
from destinations.models import Destination, Itinerary, TransportOption, HotelOption

DATA = [
 ("Kathmandu", "Bagmati", "Culture", "Capital city of temples and heritage.", "Durbar Square, Swayambhunath, Boudhanath and Pashupatinath."),
 ("Pokhara", "Gandaki", "Lakes & Adventure", "Lakeside city beneath the Annapurnas.", "Phewa Lake, paragliding, gateway to Annapurna treks."),
 ("Chitwan", "Bagmati", "Wildlife", "Jungle safaris and rhino spotting.", "Chitwan National Park, UNESCO site."),
 ("Everest", "Koshi", "Trekking", "Trek to Everest Base Camp.", "Sagarmatha National Park and Sherpa culture."),
 ("Mustang", "Gandaki", "Trekking", "Remote high-desert kingdom.", "Lo Manthang, Kali Gandaki gorge."),
 ("Lumbini", "Lumbini", "Culture", "Birthplace of Buddha.", "Maya Devi Temple and monasteries."),
]
class Command(BaseCommand):
    help = "Load sample data"
    def handle(self, *a, **k):
        for n, r, act, s, d in DATA:
            obj, _ = Destination.objects.get_or_create(name=n, defaults=dict(
                region=r, activity=act, summary=s, description=d, best_season="Oct–Nov, Mar–May", status="published"))
            Itinerary.objects.get_or_create(destination=obj, title=f"{n} 3-day highlights", defaults=dict(
                days=3, plan="Day 1: Arrival & orientation\nDay 2: Main sights\nDay 3: Local culture & departure", status="published"))
            TransportOption.objects.get_or_create(destination=obj, mode="Tourist bus", defaults=dict(schedule="Daily 07:00"))
            HotelOption.objects.get_or_create(destination=obj, name=f"{n} Heritage Inn", defaults=dict(price_range="$30–60", details="Breakfast included."))
        self.stdout.write(self.style.SUCCESS("Demo data loaded."))
