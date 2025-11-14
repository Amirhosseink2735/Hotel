from django.db import models
from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from apps.rooms.models import HotelRoom

#-----------------------------------------------------------------------------------
    
class DiscountBasket(models.Model):
    discount_title=models.CharField(max_length=100,verbose_name="عنوان سبد تخفیف")
    start_date=models.DateTimeField(verbose_name="تاریخ شروع")
    end_date=models.DateTimeField(verbose_name="تاریخ پایان")
    discount=models.IntegerField(verbose_name="درصد تخفیف",validators=[MinValueValidator(0),MaxValueValidator(100)])
    is_active=models.BooleanField(default=False,verbose_name="وضعیت")
    

    class Meta:
        verbose_name="سبد تخفیف"
        verbose_name_plural="سبدهای تخفیف"


    def __str__(self):
        return self.discount_title
     
#-----------------------------------------------------------------------------------
        
    
class DiscountBasketDetails(models.Model):
    discount_basket=models.ForeignKey(DiscountBasket,on_delete=models.CASCADE,verbose_name="سبد تخفیف",related_name="discount_basket_details1")
    room=models.ForeignKey(HotelRoom,on_delete=models.CASCADE,verbose_name="اتاق",related_name="discount_basket_details2")


#-----------------------------------------------------------------------------------

