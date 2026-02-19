from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Restaurant, Reservation


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = [
            "id",
            "name",
            "description",
            "address",
            "phone",
            "opening_time",
            "closing_time",
            "max_capacity",
        ]


class ReservationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    restaurant = serializers.PrimaryKeyRelatedField(queryset=Restaurant.objects.all())

    class Meta:
        model = Reservation
        fields = [
            "id",
            "restaurant",
            "user",
            "name",
            "email",
            "phone",
            "date",
            "time",
            "party_size",
            "status",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["status", "created_at", "updated_at"]



