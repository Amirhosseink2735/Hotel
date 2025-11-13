from django.urls import path
import apps.blog.views as vv
app_name="blog"

urlpatterns = [
    path("last_blogs/",vv.last_blogs,name="last_blogs"),
    path("blog_detail/<slug:slug>",vv.Blog_Detail.as_view(),name="blog_detail"),
    
]
