from django.contrib import admin
from .models import Reservation,ReservationItem

#-------------------------------------------------------------------------
class ReservationItemInline(admin.TabularInline):
    model = ReservationItem
    extra = 1
    fields = ("room", "room_count", "guest_count", "price")


#-------------------------------------------------------------------------
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display=("customer","hotel","status","checkin_date","checkout_date","is_finally")
    list_filter=("register_date","hotel")
    
    inlines=[ReservationItemInline,]
#-------------------------------------------------------------------------
@admin.register(ReservationItem)
class ReservationItemAdmin(admin.ModelAdmin):
    list_display=("room","reservation","price","room_count","guest_count")
    list_filter=("room","price")

#-------------------------------------------------------------------------

