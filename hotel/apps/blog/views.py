from django.shortcuts import render
from django.views import View
from .models import BlogGroup,Blog
from django.db.models import Q

#----------------------------------------------------------------
#اخرین بلاگ های ما 

def last_blogs(request):
    blogs=Blog.objects.filter(Q(is_active=True)).order_by("-register_date")[:3]
    
    return render(request,"blog/last_blogs.html",{"blogs":blogs})


#----------------------------------------------------------------




