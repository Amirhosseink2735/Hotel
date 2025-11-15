from django.shortcuts import render,get_object_or_404
from django.db.models import Q,Count,Min
from django.views import View
from .models import Hotel,Hotel_Group,HotelRoom,Room,City,Khdamat,RoomAmenity,Amenity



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

#برای نشان دادن هتل ها براساس نوع تخت هایشان 
class Show_hotel_with_type_of_room(View):
    def get(self,request,slug):
        type1=get_object_or_404(Room,slug=slug)
        hotels=Hotel.objects.filter(Q(hotel_rooms__room_type=type1)&Q(is_active=True)).distinct()
        count=Hotel.objects.filter(Q(hotel_rooms__room_type=type1)&Q(is_active=True)).count()
        
        facility_list=request.GET.getlist("facility")
        if facility_list:
            hotels=hotels.filter(k_hotel__in=facility_list)
        
        stars_id=request.GET.getlist("hotel-star")   
        if stars_id:
            hotels=hotels.filter(star__in=stars_id)    
        
        context={
            "hotels":hotels,
            "count":count,
        }    
        
        return render(request,"rooms/show_hotels.html",context)
 

#-------------------------------------------------------------
#برای جزعیات هتل 
#کار فیلتر هم انجام میدهد 
import re 
class Hotel_Details(View):
    def get(self,request,slug):
        hotel = get_object_or_404(Hotel,slug=slug)
        rooms = hotel.hotel_rooms.all()
        count = rooms.count()

        prices = [item.get_price_by_discounts() for item in rooms]
        min_price = min(prices)
        max_price = max(prices)

        price_str = request.GET.get("price") 

        if price_str:  
            numbers = re.findall(r'\d+', price_str)

            if len(numbers) >= 2:  
                min_price1 = int(numbers[0])
                max_price1 = int(numbers[1])

                rooms = rooms.filter(
                    Q(price__gte=min_price1) & Q(price__lte=max_price1)
                )

        list_type_id = request.GET.getlist("room-type")
        list_type_id = [int(x) for x in list_type_id if x.isdigit()]
        
        if list_type_id:
            rooms = rooms.filter(room_type__id__in=list_type_id)

        context = {
            "hotel":hotel,
            "rooms":rooms,
            "count":count,   
            "min_price":min_price,
            "max_price":max_price,
        }
        
        return render(request,"rooms/rooms_list.html",context)




#-------------------------------------------------------------
#برای هتل های موجود در شهر 

class Hotels_in_City(View):
    def get(self,request,slug):
        city=get_object_or_404(City,slug=slug)
        hotels=city.city_of_hotel.filter(Q(is_active=True)).distinct()
        count=city.city_of_hotel.filter(Q(is_active=True)).count()
        
        
        facility_list=request.GET.getlist("facility")
        if facility_list:
            hotels=hotels.filter(k_hotel__in=facility_list)
        
        stars_id=request.GET.getlist("hotel-star")   
        if stars_id:
            hotels=hotels.filter(star__in=stars_id)    
        
        
        
        
        context={
            "hotels":hotels,
            "count":count,
        }

        return render(request,"rooms/show_hotels.html",{"hotels":hotels})
        
#-------------------------------------------------------------

#برای نمایش اتاق تکی
class Show_Room(View):
    def get(self,request,slug):
        room=get_object_or_404(HotelRoom,slug=slug)
        gallerys=room.gallery.all()
        hotel_id=room.hotel.id
        hotel=Hotel.objects.get(Q(id=hotel_id))
        khadamats=Khdamat.objects.filter(Q(hotel=hotel))
        amenitys=room.a_room.all()

        
        context={
            "room":room,
            "gallerys":gallerys,
            "khadamats":khadamats,
            "amenitys":amenitys,
        }
        
        
        return render(request,"rooms/show_single_room.html",context)


#-------------------------------------------------------------

#اوردن نوع اتاق ها جهت فیلتر کردن 
def get_rooms_type(request,slug):

    hotel=get_object_or_404(Hotel,slug=slug)
    room_types=hotel.hotel_rooms.all()
    
    context={
        "room_types":room_types,

    }
    
    return render(request,"rooms/get_rooms_type.html",context)


#-------------------------------------------------------------
#گرفتن امکانات هتل برای هتل 

def get_khadmat(request):
    
    khadmats = Khdamat.objects.values('title').annotate(id=Min('id'))
    khadmats = Khdamat.objects.filter(id__in=[item['id'] for item in khadmats])[:5]
    
    return render(request,"rooms/khadmat.html",{"khadmats":khadmats})


#-------------------------------------------------------------




