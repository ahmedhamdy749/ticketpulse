from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, VenueViewSet, list_seats, seed_seats

router = DefaultRouter()
router.register("venues", VenueViewSet)
router.register("events", EventViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("events/<int:event_id>/seats/seed/", seed_seats, name="seed-seats"),
    path("events/<int:event_id>/seats/", list_seats, name="list-seats"),
]
