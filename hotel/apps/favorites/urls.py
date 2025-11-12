from django.contrib import admin
from django.urls import path
import apps.favorites.views as vv
app_name="fav"

urlpatterns = [
    path("add_hotel/",vv.add_favorite_hotel.as_view(),name="add_hotel"),
    

]
