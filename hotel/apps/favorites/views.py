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


