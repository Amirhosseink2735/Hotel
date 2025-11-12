from django.shortcuts import render,get_object_or_404
from django.db.models import Q
from .models import Favorite
from django.contrib.auth.mixins import LoginRequiredMixin
from apps.accounts.models import Customuser
from django.http import HttpResponse
from django.views import View
from apps.rooms.models import Hotel,HotelRoom

#-----------------------------------------------------------------------

#برای اضافه کردن هتل به علاقه مندی ها 
class add_favorite_hotel(LoginRequiredMixin,View):
    def get(self,request):
        hotel_id=request.GET.get("hotel_id")
        hotel=get_object_or_404(Hotel,id=hotel_id)
        user=request.user
        status=Favorite.objects.filter(Q(hotel=hotel) & Q(favorite_user=user)).exists()
        if status==False:
            fav=Favorite.objects.create(
                hotel=hotel,
                favorite_user=user,
            )
            return HttpResponse("به لیست علاقه مندی ها افزوده شد .")
            
        else:
            fav=Favorite.objects.get(Q(hotel=hotel) & Q(favorite_user=user)).delete()
            return HttpResponse("از لیست علاقه مندی ها  حذف شد ")
    
    
#-----------------------------------------------------------------------

#برای اضافه کردن به اتاق های مورد علاقه 
class Add_favorite_room(View):
    def get(self,request):
        room_id=request.GET.get("room_id")
        hotel_room=get_object_or_404(HotelRoom,id=room_id)
        user=request.user
        status=Favorite.objects.filter(Q(favorite_user=user) & Q(hotel_room=hotel_room)).exists()
        if status==False:
            fav=Favorite.objects.create(
                favorite_user=user,
                hotel_room=hotel_room,                
            )        
            return HttpResponse("با موفقیت به لیست علاقه مندی ها اضافه شد .")
        else:
            Favorite.objects.get(
                favorite_user=user,
                hotel_room=hotel_room,
            ).delete()
            return HttpResponse("با موفقیت از لیست علاقه مندی ها حذف شد.")

#-----------------------------------------------------------------------
