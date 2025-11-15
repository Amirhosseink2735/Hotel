from django.db import models
from django.utils import timezone
from utils import FileUpload
from django.urls import reverse
from middlewares.middlewares import RequestMiddleware  

#---------------------------------------------------------------------------


class City(models.Model):
    city_name=models.CharField(verbose_name="شهر",max_length=30)
    file_upload=FileUpload("img","city")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر شهر")
    is_active=models.BooleanField(verbose_name="وضعیت فعال /غیر فعال",default=True)
    slug=models.SlugField(max_length=200,null=True)
    
    
    #شمارش هتل های در یک شهر
    def count_hotel(self):
        c=0
        for hotel in self.city_of_hotel.all():
            c=c+1
            
        return c
    
    #-----------------------------
    
    def get_absolute_url(self):
        return reverse("rooms:hotels_in_city", kwargs={"slug": self.slug})
    
    #-----------------------------
        
    def __str__(self):
        return self.city_name
    
    class Meta:
        verbose_name="شهر "
        verbose_name_plural="شهرها"
        


#------------------------------------------------------------------------------
class Room(models.Model):
    rooms_type=models.CharField(verbose_name="نوع اتاق ها ",max_length=30)
    file_upload=FileUpload("img","room")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر ",null=True,blank=True)
    register_date=models.DateTimeField(auto_now_add=True,verbose_name="تاریخ درج")
    published_date=models.DateTimeField(auto_now=True,verbose_name="تارخ اخرین بروزرسانی")
    is_active=models.BooleanField(verbose_name="وضعیت فعال /غیر فعال",default=True)
    slug=models.SlugField(max_length=200,null=True)
    

    
    def __str__(self):
        return self.rooms_type
    
    class Meta:
        verbose_name="انواع اتاق "
        verbose_name_plural="نوع های اتاق ها "
        
#------------------------------------------------------------------------------
class Hotel_Group(models.Model):
    group_title=models.CharField(verbose_name="گروه هتل ",max_length=300)
    file_upload=FileUpload("img","grouphotel")
    image_name=models.ImageField(verbose_name="تصویر گروه هتل ",upload_to=file_upload.upload_to)
    slug=models.SlugField(max_length=200,null=True)
    
    
    
    def __str__(self):
        return self.group_title
    
    class Meta:
        verbose_name="گروه هتل "
        verbose_name_plural="گروهای هتل "
        

#------------------------------------------------------------------------------
class Feature(models.Model):
    feature_name=models.CharField(max_length=100,verbose_name="نام ویزگی")

    def __str__(self):
        return self.feature_name
    class Meta:
        verbose_name="ویزگی"
        verbose_name_plural="ویزگی ها"
        
#------------------------------------------------------------------------------
from apps.accounts.models import Customuser
from slugify import slugify 
class Hotel(models.Model):
    hotel_name=models.CharField(max_length=60,verbose_name="نام هتل")
    user=models.ForeignKey(Customuser,verbose_name="کاربر ثبت کننده ",null=True,blank=True,related_name="user_hotel",on_delete=models.CASCADE)
    address=models.TextField(verbose_name="ادرس هتل :")
    city=models.ForeignKey(City,on_delete=models.CASCADE,verbose_name="شهر هتل",related_name="city_of_hotel")
    hotel_group=models.ForeignKey(Hotel_Group,on_delete=models.CASCADE,verbose_name="گروه هتل ",related_name="group_of_hotel",null=True,blank=True)
    count_of_livingrooms=models.PositiveIntegerField(verbose_name="تعدادلابی ",default=1)
    file_upload=FileUpload("img","hotel")
    image_name=models.ImageField(verbose_name="تصویر اصلی هتل ",upload_to=file_upload.upload_to)
    is_active=models.BooleanField(verbose_name="وضعیت فعال /غیر فعال",default=True)
    slug=models.SlugField(max_length=200,null=True)
    register_date=models.DateTimeField(auto_now_add=True,verbose_name="تاریخ درج")
    published_date=models.DateTimeField(auto_now=True,verbose_name="تارخ اخرین بروزرسانی")
    star=models.IntegerField(default=1,verbose_name="تعداد ستاره هتل ")
    features=models.ManyToManyField(Feature,through="hotelFeature")
    descriptions=models.TextField(verbose_name="توضیحات اتاق ",null=True,blank=True)
    by_user=models.BooleanField(verbose_name="اضافه شده توسط کاربر",default=False)
    

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.hotel_name)
            slug = base_slug
            counter = 1

            while Hotel.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)
    
    
    
    
    def __str__(self):
        return f"{self.hotel_name} "
    
    
    
    class Meta:
        verbose_name='هتل'
        verbose_name_plural="هتل ها"
    
    
    def get_absolute_url(self):
        return reverse("rooms:hotel_details", kwargs={"slug": self.slug})
    
    
    
    def favorite_status(self):
        request=RequestMiddleware(get_response=None)
        request=request.thread_local.current_request    
        user=request.user
        status=self.fav_hotel.filter(favorite_user=user).exists()

        return status
     
#------------------------------------------------------------------------------
#امکانات رفاهی 
class Amenity(models.Model):
    title=models.CharField(verbose_name="امکانات رفاهی ",max_length=300,null=True,blank=True)
    is_active=models.BooleanField(verbose_name="وضعیت فعال /غیر فعال",default=True)
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name="امکان رفاهی "
        verbose_name_plural="امکانات رفاهی "
        
        
#------------------------------------------------------------------------------


class HotelRoom(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="hotel_rooms")
    room_type = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="room_hotels")
    count = models.PositiveIntegerField(verbose_name="تعداد این اتاق در هتل")
    price = models.PositiveIntegerField(verbose_name="قیمت هر شب برای این نوع اتاق")
    slug=models.SlugField(max_length=200,null=True)
    descriptions=models.TextField(verbose_name="توضیحات اتاق ",null=True,blank=True)
    amenities = models.ManyToManyField(Amenity, through="RoomAmenity")
    
    def get_absolute_url(self):
        return reverse("rooms:show_room", kwargs={"slug": self.slug})
    
    def status_fav_room(self):
        request=RequestMiddleware(get_response=None)
        request=request.thread_local.current_request    
        user=request.user
        status=self.fav_romm.filter(favorite_user=user).exists()

        return status       
    
    def get_price_by_discounts(self):
        discount=0
        l1=[]
        for item in self.discount_basket_details2.all():
            if(
                item.discount_basket.start_date <= timezone.now() and 
                item.discount_basket.end_date >= timezone.now() and
                item.discount_basket.is_active ==True
            ):
                l1.append(item.discount_basket.discount)
        if len(l1):
            discount=max(l1)
        
        d_price=self.price - (self.price*discount/100)
        return d_price
    
    
    
    
    class Meta:
        verbose_name="مشخصات اتاق هتل ها "
        verbose_name_plural="مشخصات اتاق های هتل ها "
#------------------------------------------------------------------------------

class RoomGallery(models.Model):
    hotel_room = models.ForeignKey(HotelRoom,on_delete=models.CASCADE,verbose_name='اتاق این هتل',related_name="gallery",null=True,blank=True)
    file_upload=FileUpload("img","hotelroom")
    image_name=models.ImageField(verbose_name="تصویر اتاق",upload_to=file_upload.upload_to)

    class Meta:
        verbose_name="گالری اتاق"
        verbose_name_plural="گالری اتاق‌ها"

#---------------------------------------------------------------------------------

        
class FeatureValue(models.Model):
    value_title=models.CharField(max_length=100,verbose_name="مقدار ویزگی")
    feature=models.ForeignKey(Feature,on_delete=models.CASCADE,verbose_name="ویزگی",related_name="feature_values")
    
    def __str__(self):
        return f"{self.id}  {self.value_title}"
    
    class Meta:
        verbose_name="مقدار ویزگی"
        verbose_name_plural="مقدار ویزگی ها"
#---------------------------------------------------------------------------------
class HotelFeature(models.Model):
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,verbose_name="هتل",related_name="hotel_feature")
    feature=models.ForeignKey(Feature,on_delete=models.CASCADE,verbose_name="ویزگی")
    value=models.CharField(max_length=100,verbose_name="مقدار ویزگی هتل ")
    filter_value=models.ForeignKey(FeatureValue,null=True,blank=True,on_delete=models.CASCADE,verbose_name="مقدار فیلتر")
    
    def __str__(self):
        return f"{self.hotel} - {self.feature} : {self.value}"
    
    
    class Meta:
        verbose_name="ویزگی هتل"
        verbose_name_plural="ویزگی های هتل ها "
        
#---------------------------------------------------------------------------------        
class Khdamat(models.Model):
    title=models.CharField(verbose_name="نام خدمات",null=True,blank=True,max_length=90)
    hotel=models.ForeignKey(Hotel,verbose_name="هتل دارای خدمات ",on_delete=models.CASCADE,related_name="k_hotel")
    
    
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name="خدمات هتل "
        verbose_name_plural="خدماتهای هتل ها "
        
        
        
#---------------------------------------------------------------------------------   



class RoomAmenity(models.Model):
    room = models.ForeignKey(HotelRoom, on_delete=models.CASCADE,related_name="a_room")
    amenity = models.ForeignKey(Amenity, on_delete=models.CASCADE,related_name="a_a")


 
 
#---------------------------------------------------------------------------------   

