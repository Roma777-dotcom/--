from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("datetime_app.urls")),
    path("", include("multiplication_app.urls")),
    path("", include("programmer_day_app.urls")),
]
