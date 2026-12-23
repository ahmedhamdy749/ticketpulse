from django.contrib import admin
from django.urls import include, path
from catalog.views import healthz

urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", healthz, name="healthz"),
    path("api/catalog/", include("catalog.urls")),
]
