from django.contrib import admin
from django.urls import path
import apps.booking.views as vv
app_name="book"

urlpatterns = [
    path("submit_booking/<slug:slug>",vv.Submit_Booking_Hotel.as_view(),name="submit_booking"),

]
