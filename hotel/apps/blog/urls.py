from django.urls import path
import apps.blog.views as vv
app_name="blog"

urlpatterns = [
    path("last_blogs/",vv.last_blogs,name="last_blogs"),
    path("blog_detail/<slug:slug>",vv.Blog_Detail.as_view(),name="blog_detail"),
    path("get_blog_group/",vv.get_blog_group,name="get_blog_group"),
    path("blog_list/<slug:slug>",vv.Blog_lists.as_view(),name="blog_list"),
    
]
