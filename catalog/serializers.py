from rest_framework import serializers
from .models import Event, Seat, Venue


class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields = ["id", "name", "city", "rows", "cols", "created_at"]


class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ["id", "event", "row_label", "seat_number", "price", "status", "version"]


class EventSerializer(serializers.ModelSerializer):
    venue_name = serializers.CharField(source="venue.name", read_only=True)

    class Meta:
        model = Event
        fields = ["id", "venue", "venue_name", "title", "starts_at", "base_price", "created_at"]
