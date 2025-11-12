from django.shortcuts import render
from django.views import View
from apps.rooms.models import HotelRoom
from django.db.models import Min

#----------------------------------------------------------
#فیلتر کردن 
class Search_Result(View):
    def get(self,request):
        city=request.GET.get("destination")
        
        
        return render(request,"search/search_result.html")

#----------------------------------------------------------
#انواع اتاق برای فیلتر 

def get_rooms_type(request):
    rooms = HotelRoom.objects.values('room_type').annotate(id=Min('id'))
    rooms = HotelRoom.objects.filter(id__in=[item['id'] for item in rooms])[:5]
    
    return render(request,"search/get_rooms.html",{"rooms":rooms})




