from django.db import transaction
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Event, Seat, Venue
from .serializers import EventSerializer, SeatSerializer, VenueSerializer


class VenueListCreateView(generics.ListCreateAPIView):
    queryset = Venue.objects.all()
    serializer_class = VenueSerializer


class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.select_related("venue").all()
    serializer_class = EventSerializer


class EventSeatsView(generics.ListAPIView):
    serializer_class = SeatSerializer

    def get_queryset(self):
        return Seat.objects.filter(event_id=self.kwargs["event_id"])


class SeedEventSeatsView(APIView):
    """Generates a grid of seats based on the event's venue rows and cols."""

    def post(self, request, event_id):
        event = generics.get_object_or_404(Event.objects.select_related("venue"), pk=event_id)
        created_count = 0

        with transaction.atomic():
            for r in range(event.venue.rows):
                row_label = chr(ord("A") + r) if r < 26 else f"R{r + 1}"
                for c in range(1, event.venue.cols + 1):
                    _, created = Seat.objects.get_or_create(
                        event=event,
                        row_label=row_label,
                        seat_number=c,
                        defaults={"price": event.base_price},
                    )
                    if created:
                        created_count += 1

        return Response(
            {"event_id": event.id, "seats_created": created_count},
            status=status.HTTP_201_CREATED,
        )
