from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from .models import Destination, Itinerary

def home(request):
    featured = Destination.objects.filter(status="published")[:6]
    return render(request, "home.html", {"featured": featured})

def destination_list(request):
    qs = Destination.objects.filter(status="published")
    q = request.GET.get("q", "").strip()
    region = request.GET.get("region", "")
    activity = request.GET.get("activity", "")
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(summary__icontains=q) | Q(description__icontains=q))
    if region:
        qs = qs.filter(region=region)
    if activity:
        qs = qs.filter(activity=activity)
    base = Destination.objects.filter(status="published")
    return render(request, "destination_list.html", {
        "destinations": qs, "q": q, "region": region, "activity": activity,
        "regions": base.order_by().values_list("region", flat=True).distinct(),
        "activities": base.order_by().values_list("activity", flat=True).distinct(),
    })

def destination_detail(request, pk):
    d = get_object_or_404(Destination, pk=pk, status="published")
    return render(request, "destination_detail.html", {
        "d": d, "itineraries": d.itineraries.filter(status="published"),
        "transport": d.transport.all(), "hotels": d.hotels.all()})

def itinerary_list(request):
    its = Itinerary.objects.filter(status="published", destination__status="published").select_related("destination")
    return render(request, "itinerary_list.html", {"itineraries": its})
