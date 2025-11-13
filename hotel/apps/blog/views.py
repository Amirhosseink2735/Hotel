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
#برای لیست بلاک ها 

class Blog_lists(View):
    def get(self,request,slug):
        blog_group=get_object_or_404(BlogGroup,slug=slug)
        blogs=Blog.objects.filter(Q(is_active=True) & Q(blog_group=blog_group)).order_by("-register_date")[:6]
   
        context={
            "blogs":blogs,
            "blog_group":blog_group
        }
        
        return render(request,"blog/blog_list.html",context)


#----------------------------------------------------------------



