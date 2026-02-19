# from django.apps import AppRegistryNotReady, AppConfig
from django.apps import AppConfig
from django.core.exceptions import AppRegistryNotReady

class BookingsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "bookings"


