from django.contrib import admin
from django.urls import path
import apps.accounts.views as vv

app_name="accounts"
urlpatterns = [
    path("register/",vv.RegisterView.as_view(),name="register"),
    path("login/",vv.login_user.as_view(),name="login"),
    path("logout_user/",vv.logout_user,name="logout_user"),
    path("forgot_password/",vv.ForgotPassword.as_view(),name="forgot_password"),
    path("verify_user/",vv.Verify_user.as_view(),name="verify_user"),
    path("change_password/",vv.Change_Password.as_view(),name="change_password"),
    path("dashboard/",vv.Dashboard.as_view(),name="dashboard"),
    path("peofile/",vv.Peofile.as_view(),name="peofile"),
    path("my_res/",vv.My_Reservations.as_view(),name="my_res"),
    path("delete_res/<uuid:code>",vv.delete_res,name="delete_res"),
    path("add_hotel/",vv.Add_Hotel_BY_User.as_view(),name="add_hotel"),
    path("get_khadamat/",vv.get_khadamat,name="get_khadamat"),
    path("my_list/",vv.My_List.as_view(),name="my_list"),
    path("delete_from_mylist/<slug:slug>",vv.delete_from_mylist,name="delete_from_mylist"),
    path("show_wishlist/",vv.Show_Wishlist.as_view(),name="show_wishlist"),
    path("delete_from_wishlist/<slug:slug>",vv.delete_from_wishlist,name="delete_from_wishlist"),
    path("setting/",vv.Setting.as_view(),name="setting"),


    
]
