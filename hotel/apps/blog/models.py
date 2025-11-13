from django.db import models
from utils import FileUpload
from apps.accounts.models import Customuser
from apps.rooms.models import Hotel
from django.urls import reverse

#------------------------------------------------------------------------------


class BlogGroup(models.Model):
    group_name=models.CharField(verbose_name="نام گروه",max_length=100)
    is_active=models.BooleanField(default=False,verbose_name="وضعیت فعال/غیرفعال")
    register_date=models.DateTimeField(auto_now_add=True,verbose_name="زمان درج")
    slug=models.SlugField(null=True,blank=True,max_length=200,verbose_name="اسلاگ گروه ")

    def __str__(self):
        return f"{self.group_name}"
    
    class Meta:
        verbose_name="گروه مقاله"
        verbose_name_plural="گروهای مقالات"
      
    
    
#------------------------------------------------------------------------------

class Blog(models.Model):
    blog_name=models.CharField(verbose_name="نام مقاله",max_length=100)
    blog_title=models.CharField(verbose_name="عنوان",null=True,blank=True,max_length=100)
    author=models.ForeignKey(Customuser,verbose_name="نویسنده مقاله",on_delete=models.CASCADE,related_name="author_blog")
    file_upload=FileUpload("blog","brand")
    image_name=models.ImageField(upload_to=file_upload.upload_to,verbose_name="تصویر مقاله")
    is_active=models.BooleanField(default=False,verbose_name="وضعیت فعال/غیرفعال")
    blog_text=models.TextField(verbose_name="متن مقاله")
    description=models.TextField(verbose_name="توضیحات",null=True,blank=True)
    hotel=models.ForeignKey(Hotel,on_delete=models.CASCADE,related_name="blog_hotel",null=True,blank=True)
    register_date=models.DateTimeField(auto_now_add=True,verbose_name="زمان درج")
    published_date=models.DateTimeField(auto_now=True,verbose_name="تاریخ انتشار")
    slug=models.SlugField(null=True,blank=True,max_length=200)
    blog_group=models.ManyToManyField(BlogGroup,verbose_name="والد مقاله",related_name="blog_group1")
    
    def __str__(self):
        return f"{self.blog_name} - {self.blog_title}"
    
    def get_absolute_url(self):
        return reverse("blog:blog_details", kwargs={"slug": self.slug})
    
    
    
    
    class Meta:
        verbose_name="مقاله"
        verbose_name_plural="مقالات"
    

#------------------------------------------------------------------------------


class Blogallery(models.Model):
    hotel_room = models.ForeignKey(Blog,on_delete=models.CASCADE,verbose_name='تصاویر مقاله',related_name="b_gallery",null=True,blank=True)
    file_upload=FileUpload("img","blog")
    image_name=models.ImageField(verbose_name="تصویر مقاله",upload_to=file_upload.upload_to)
    
    class Meta:
        verbose_name="گالری مقاله"
        verbose_name_plural="گالری های مقالات"
        
#------------------------------------------------------------------------------
