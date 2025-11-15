from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Q
from django.views import View
from .models import ReservationItem,Reservation
from apps.accounts.models import Customer,Customuser
from apps.rooms.models import HotelRoom
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages


#---------------------------------------------------------

#برای رزرو هتل 
class Submit_Booking_Hotel(LoginRequiredMixin,View):
    def get(self,request,slug):
        room=get_object_or_404(HotelRoom,slug=slug)
        user=request.user
        try:
            customer=get_object_or_404(Customer,user=user)
        except:
            customer=Customer.objects.create(
                user=user,
                phone_number=user.mobile_number,
            )
            
        
        
        reserv=Reservation.objects.create(
            customer=customer,
            hotel=room.hotel,
            status="pending",
            checkin_date=request.GET.get("journey-date"),
            checkout_date=request.GET.get("return-date"), 
        )
        price=room.price
        if room.get_price_by_discounts:
            price=room.get_price_by_discounts()
        
        reservitem=ReservationItem.objects.create(
            room=room,
            reservation=reserv,
            price=price,
        )
        room.count=room.count-1
        room.save()
        
        
        
        messages.success(request,"رزرو ثبت شد .")
        
        return redirect("rooms:show_room",slug)

#---------------------------------------------------------------------------------------

