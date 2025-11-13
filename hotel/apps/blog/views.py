from django.shortcuts import render,get_object_or_404
from django.views import View
from .models import BlogGroup,Blog
from django.db.models import Q

#----------------------------------------------------------------
#اخرین بلاگ های ما 

def last_blogs(request):
    blogs=Blog.objects.filter(Q(is_active=True)).order_by("-register_date")[:3]
    
    return render(request,"blog/last_blogs.html",{"blogs":blogs})


#----------------------------------------------------------------
#برای جزعیات مقاله
class Blog_Detail(View):
    def get(self,request,slug):
        blog=get_object_or_404(Blog,slug=slug)
        gallerys=blog.b_gallery.all()[:2]
        
        context={
            "blog":blog,
            "gallerys":gallerys
        }
        
        return render(request,"blog/blog_detail.html",context)


#----------------------------------------------------------------
#برای دسته بندی های در صفحه جزعیات مقاله 
def get_blog_group(request):
    groups=BlogGroup.objects.filter(Q(is_active=True)).order_by("-register_date")[:5]
    print(groups)
    return render(request,"blog/get_blog_group.html",{"groups":groups})



#----------------------------------------------------------------




