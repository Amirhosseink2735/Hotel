from django.contrib import admin
from django.urls import path
import apps.search.views as vv
app_name="search"

urlpatterns = [
    path("result/",vv.Search_Result.as_view(),name="result"),
    path("get_rooms_type/",vv.get_rooms_type,name="get_rooms_type"),
    
]
