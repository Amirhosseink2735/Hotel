from django.contrib import admin
from .models import City,Room,Hotel_Group,Hotel,HotelRoom,RoomGallery,FeatureValue,Feature,HotelFeature,Khdamat,RoomAmenity,Amenity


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
class RoomGalleryInline(admin.TabularInline):
    model = RoomGallery
    extra = 3

class RoomAmenitAdmin(admin.TabularInline):
    model=RoomAmenity


@admin.register(HotelRoom)
class HotelRoomAdmin(admin.ModelAdmin):
    list_display = ("hotel", "room_type", "count", "price")
    inlines = [RoomGalleryInline,RoomAmenitAdmin]

#----------------------------------------------------------------------------


class Hotel_room_inline(admin.TabularInline):
    model=HotelRoom



class HotelFeatureAdmin(admin.TabularInline):
    model=HotelFeature   
    
class KadamatAdmin(admin.TabularInline):
    model=Khdamat
    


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
    list_display=("hotel_name","is_active","hotel_group","count_of_livingrooms","city","by_user")
    list_filter=("is_active","hotel_group")
    list_editable=("is_active",)
    inlines=[Hotel_room_inline,HotelFeatureAdmin,KadamatAdmin]
    actions=[active_hotel,de_active_hotel]
    
#----------------------------------------------------------------------------  

class FeatureValueInline(admin.TabularInline):
    model=FeatureValue  
    extra=3 
@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display=("feature_name","display_feature_values")
    list_filter=("feature_name",)
    search_fields=("feature_name",)
    ordering=("feature_name",) 
    inlines=[FeatureValueInline,]
    
    def display_group(self,obj):
        return ",".join([group.group_title for group in obj.product_group.all()]) 
    
    
    def display_feature_values(self,obj):
        return " , ".join([feature_value.value_title for feature_value in obj.feature_values.all()])
    
    display_feature_values.short_description = "مقادیر ویژگی‌ها"
    display_group.short_description = "گروه‌ها"

#----------------------------------------------------------------------------  
@admin.register(Amenity)

class AmenityAdmin(admin.ModelAdmin):
    list_display=("title","is_active")
    list_editable=("is_active",)
    list_filter=("title","is_active")

#----------------------------------------------------------------------------  
