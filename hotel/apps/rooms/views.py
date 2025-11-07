from django.shortcuts import render
from django.db.models import Q
from django.views import View
from .models import Hotel,Hotel_Group,HotelRoom,Room,City



#-------------------------------------------------------------

#برای نوع اتاق های محبوب ما
def popular_room_type(request):
    room_types=Room.objects.filter(Q(is_active=True)).order_by("-register_date")[:3]
    return render(request,"rooms/popular_room_type.html",{"types":room_types})

#-------------------------------------------------------------

#برای هتل های محبوب 
def popular_hotel(request):
    hotels=Hotel.objects.filter(Q(is_active=True)).order_by("-register_date")
    return render(request,"rooms/popular_hotel.html",{"hotels":hotels})


#-------------------------------------------------------------
#برای محبوب ترین مقاصد 
def popular_destinations(request):
    citys=City.objects.filter(Q(is_active=True))[:8]
    return render(request,"rooms/popular_destinations.html",{"citys":citys})


#-------------------------------------------------------------

