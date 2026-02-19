from rest_framework.routers import DefaultRouter

from .views import RestaurantViewSet, ReservationViewSet

router = DefaultRouter()
router.register(r"restaurants", RestaurantViewSet, basename="restaurant")
router.register(r"reservations", ReservationViewSet, basename="reservation")

urlpatterns = router.urls



