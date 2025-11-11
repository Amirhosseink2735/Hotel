from django.contrib import admin
from django.urls import path
import apps.rooms.views as vv
app_name="rooms"

urlpatterns = [
    path("popular_room_type/",vv.popular_room_type,name="popular_room_type"),
    path("popular_hotel/",vv.popular_hotel,name="popular_hotel"),
    path("popular_destinations/",vv.popular_destinations,name="popular_destinations"),
    path("show_hotel_with_type_of_room/<slug:slug>",vv.Show_hotel_with_type_of_room.as_view(),name="show_hotel_with_type_of_room"),
    path("hotel_details/<slug:slug>",vv.Hotel_Details.as_view(),name="hotel_details"),
    path("hotels_in_city/<slug:slug>",vv.Hotels_in_City.as_view(),name="hotels_in_city"),
    path("show_room/<slug:slug>",vv.Show_Room.as_view(),name="show_room"),
    path("get_rooms_type/<slug:slug>",vv.get_rooms_type,name="get_rooms_type"),
    path("get_khadmat/",vv.get_khadmat,name="get_khadmat"),

 
]
