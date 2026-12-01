from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path("admin/", admin.site.urls),
<<<<<<< HEAD
    path("accounts/", include("accounts.urls")),
=======
>>>>>>> cd3fdd573df66ea204589529f5e97f551b89297b
    path("inquiries/", include("inquiries.urls")),
    path("", include("destinations.urls")),
]
