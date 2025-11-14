from django.db import models
from apps.accounts.models import Customer
from apps.rooms.models import Hotel,HotelRoom
from django.utils import timezone
import uuid
#-----------------------------------------------------------

class Reservation(models.Model):
    STATUS_CHOICES = (
    ("pending", "در انتظار تایید"),
    ("confirmed", "تایید شده"),
    ("cancelled", "لغو شده"),
    ("completed", "انجام شده"),
)
    res_code=models.UUIDField(unique=True,default=uuid.uuid4,editable=False,verbose_name="کد تولیدی برای رزرو")
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE,verbose_name="کسی ک رزرو کرده است ",related_name="r_customer")
    hotel=models.ForeignKey(Hotel,verbose_name="هتل ",on_delete=models.CASCADE,related_name="r_hotel")
    checkin_date=models.CharField(verbose_name="تاریخ شروع ",max_length=30)
    checkout_date=models.CharField(verbose_name="تاریخ پایان ",max_length=30)
    register_date=models.DateField(default=timezone.now)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default="pending",verbose_name="وضعیت رزرو")
    is_finally=models.BooleanField(default=False,verbose_name="وضعیت نهایی")
    
    def total_price(self):
        return sum(item.price * item.room_count for item in self.ri_reservation.all())
    
    
    def __str__(self):
        return f"{self.customer} + {self.hotel}"
    
    class Meta:
        verbose_name="رزرو"
        verbose_name_plural="رزرو ها"
        
#-----------------------------------------------------------

class ReservationItem(models.Model):
    room=models.ForeignKey(HotelRoom,verbose_name="اتاق رزرو شده ",on_delete=models.CASCADE,related_name="ri_room")
    reservation=models.ForeignKey(Reservation,on_delete=models.CASCADE,related_name="ri_reservation") 
    room_count=models.PositiveIntegerField(verbose_name="تعداد اتاق های رزرو شده ",default=1)
    guest_count=models.PositiveIntegerField(verbose_name="تعداد مهمان ",default=1)
    price=models.PositiveIntegerField(verbose_name="قیمت در زمان رزرو ")
    
    
    def __str__(self):
        return f"{self.room} + {self.reservation}"
    
    class Meta:
        verbose_name="اتاق رزرو شده "
        verbose_name_plural="اتاق های رزرو شده "
        
        
#-----------------------------------------------------------









