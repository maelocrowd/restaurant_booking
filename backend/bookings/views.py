from datetime import datetime

from django.db.models import Sum
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Restaurant, Reservation
from .serializers import RestaurantSerializer, ReservationSerializer


class IsStaffOrReadOnly(permissions.BasePermission):
    """
    Allow read-only access to anyone, write access only to staff users.
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all().order_by("name")
    serializer_class = RestaurantSerializer
    permission_classes = [IsStaffOrReadOnly]


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.select_related("restaurant", "user").all().order_by("-created_at")
    serializer_class = ReservationSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve", "create", "availability"]:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=user)

    @action(detail=False, methods=["get"])
    def availability(self, request):
        """
        Simple availability check for a restaurant on a given date.
        Query params: restaurant_id, date (YYYY-MM-DD)
        """
        restaurant_id = request.query_params.get("restaurant_id")
        date_str = request.query_params.get("date")

        if not restaurant_id or not date_str:
            return Response(
                {"detail": "restaurant_id and date are required"},
                status=400,
            )

        try:
            restaurant = Restaurant.objects.get(pk=restaurant_id)
        except Restaurant.DoesNotExist:
            return Response({"detail": "Restaurant not found"}, status=404)

        try:
            date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            return Response({"detail": "Invalid date format. Use YYYY-MM-DD."}, status=400)

        total_people = (
            Reservation.objects.filter(restaurant=restaurant, date=date, status=Reservation.Status.CONFIRMED)
            .aggregate(total=Sum("party_size"))
            .get("total")
            or 0
        )

        remaining_capacity = max(restaurant.max_capacity - total_people, 0)

        return Response(
            {
                "restaurant_id": restaurant.id,
                "date": date,
                "max_capacity": restaurant.max_capacity,
                "booked": total_people,
                "remaining_capacity": remaining_capacity,
            }
        )



