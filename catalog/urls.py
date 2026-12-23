from django.urls import path
from .views import EventListCreateView, EventSeatsView, SeedEventSeatsView, VenueListCreateView

urlpatterns = [
    path("venues/", VenueListCreateView.as_view(), name="venue-list-create"),
    path("events/", EventListCreateView.as_view(), name="event-list-create"),
    path("events/<int:event_id>/seats/", EventSeatsView.as_view(), name="event-seats"),
    path("events/<int:event_id>/seats/seed/", SeedEventSeatsView.as_view(), name="event-seats-seed"),
]
