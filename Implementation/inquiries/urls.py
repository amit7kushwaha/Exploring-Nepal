from django.urls import path
from . import views
urlpatterns = [
    path("new/", views.new_inquiry, name="inquiry_new"),
    path("thanks/", views.inquiry_done, name="inquiry_done"),
]
