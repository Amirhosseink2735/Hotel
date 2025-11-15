
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("apps.main.urls",namespace="main")),
    path("accounts/",include("apps.accounts.urls",namespace="accounts")),
    path("rooms/",include("apps.rooms.urls",namespace="rooms")),
    path("book/",include("apps.booking.urls",namespace="book")),
    path("fav/",include("apps.favorites.urls",namespace="fav")),
    path("search/",include("apps.search.urls",namespace="search")),
    path("blog/",include("apps.blog.urls",namespace="blog")),
    path("discounts/",include("apps.discounts.urls",namespace="dis")),
    path("warehouse/",include("apps.warehouse.urls",namespace="war")),
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
