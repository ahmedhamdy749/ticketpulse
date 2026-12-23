from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Event, Seat, Venue
from .serializers import EventSerializer, SeatSerializer, VenueSerializer


def healthz(request):
    return JsonResponse({"status": "ok", "service": "catalog-service"})


class VenueViewSet(viewsets.ModelViewSet):
    queryset = Venue.objects.all().order_by("id")
    serializer_class = VenueSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related("venue").all().order_by("id")
    serializer_class = EventSerializer


@api_view(["POST"])
def seed_seats(request, event_id):
    event = get_object_or_404(Event.objects.select_related("venue"), pk=event_id)
    venue = event.venue
    created_count = 0

    for r in range(venue.rows):
        row_label = chr(ord("A") + r)
        for c in range(1, venue.cols + 1):
            _, created = Seat.objects.get_or_create(
                event=event,
                row_label=row_label,
                seat_number=c,
                defaults={"price": event.base_price},
            )
            if created:
                created_count += 1

    total_seats = Seat.objects.filter(event=event).count()
    return Response(
        {"event_id": event.id, "created": created_count, "total_seats": total_seats},
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def list_seats(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    seats = Seat.objects.filter(event=event)
    return Response(SeatSerializer(seats, many=True).data)
