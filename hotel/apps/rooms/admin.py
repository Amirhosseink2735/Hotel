from django.contrib import admin
from .models import City,Room,Hotel_Group,Hotel,HotelRoom,RoomGallery


#-------------------------------------------------------------------------
@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display=("city_name","is_active")
    list_editable=["is_active",]
    list_filter=("city_name",)
    
    
#----------------------------------------------------------------------------
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display=("rooms_type",)
    list_filter=("rooms_type",)
    
#------------------------------------------------------------------------------
@admin.register(Hotel_Group)
class Hotel_Group_Admin(admin.ModelAdmin):
    list_display=("group_title",)
    list_filter=("group_title",)
    
#----------------------------------------------------------------------------
class Hotel_room_inline(admin.TabularInline):
    model=HotelRoom

class Room_gallery_inline(admin.TabularInline):
    model=RoomGallery
    extra=3

def active_hotel(modeladmin,request,queryset):
    res=queryset.update(is_active=True)
    message=f"تعداد {res}فعال شد "
    modeladmin.message_user(request,message)
    
    
def de_active_hotel(modeladmin,request,queryset):
    res=queryset.update(is_active=False)
    message=f"تعداد {res}غیر فعال شد "
    modeladmin.message_user(request,message)

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display=("hotel_name","is_active","hotel_group","count_of_livingrooms","city")
    list_filter=("is_active","hotel_group")
    list_editable=("is_active",)
    inlines=[Hotel_room_inline,Room_gallery_inline]
    actions=[active_hotel,de_active_hotel]
    
#----------------------------------------------------------------------------  





