from django.shortcuts import render
from django.views import View
from apps.rooms.models import HotelRoom,Room,City
from django.db.models import Min,Q

#----------------------------------------------------------__icontains
#جستجو کردن 
class Search_Result(View):
    def get(self,request):
        city_name=request.GET.get("destination").strip()
        city=City.objects.filter(city_name__icontains=city_name).first()

        
        room_type_id=request.GET.get("room-type")
        if room_type_id:
            room_type=Room.objects.get(id=room_type_id)
        
            rooms=HotelRoom.objects.filter(room_type=room_type,hotel__city__city_name__icontains=city_name)
            count=HotelRoom.objects.filter(room_type=room_type,hotel__city__city_name__icontains=city_name).count()
        else:
            rooms=[]
            count=0

        context={
            "rooms":rooms,
            "count":count,
        }
        
        return render(request,"search/search_result.html",context)

#----------------------------------------------------------
#انواع اتاق برای فیلتر 

def get_rooms_type(request):
    rooms = HotelRoom.objects.values('room_type').annotate(id=Min('id'))
    rooms = HotelRoom.objects.filter(id__in=[item['id'] for item in rooms])[:5]
    
    return render(request,"search/get_rooms.html",{"rooms":rooms})

#----------------------------------------------------------



