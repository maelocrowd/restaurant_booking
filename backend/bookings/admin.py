from django.contrib import admin

from .models import Restaurant, Reservation


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("name", "opening_time", "closing_time", "max_capacity")
    search_fields = ("name", "address")


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("name", "restaurant", "date", "time", "party_size", "status")
    list_filter = ("restaurant", "status", "date")
    search_fields = ("name", "email", "phone")



