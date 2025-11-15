from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from django.db.models import Q,Min
from .models import Customuser,Customer
from .forms import RegisterForm,LoginForm,ForgotForm,Verify_Form,ChangePassForm,SettingForm
from django.contrib import messages
from utils import create_random_code
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from apps.booking.models import Reservation,ReservationItem
from apps.rooms.models import City,Hotel,Khdamat
from apps.favorites.models import Favorite

#--------------------------------------------------------------
#برای ثبت نام 


class RegisterView(View):
    def get(self,request):
        form=RegisterForm()
        return render(request,"accounts/register.html",{"form":form})

    def post(self,request):
        form=RegisterForm(request.POST)
        v=request.POST.get("m1")
        if v=='ok':    
            if form.is_valid():
                cd=form.cleaned_data

                try:
                    user=Customuser.objects.get(mobile_number=cd["mobile_number"])
                    messages.error(request,"شما قبلا ثبت نام کردید","danger")
                    return redirect("main:index")#عوضش کن با صفحهی ورود 
                except:
                    user=Customuser.objects.create_user(
                        mobile_number=cd["mobile_number"],
                        email=cd["email"],
                        )
                
                    user.set_password(cd["password"])
                    user.save()
                    messages.success(request,"ثبت نام با موفقیت انجام شد ","success")
                    return redirect("main:index")#عوضش کن با صفحهی ورود 
            else:
                messages.error(request,"فرم معتبر نمی باشد ","danger")
                return redirect("accounts:register")
        else:
            messages.error(request,"با شرایط سایت موافقت کنید","danger")
            return redirect("accounts:register")

#-----------------------------------------------------------------------------
#برای ورود
class login_user(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"accounts/login.html",{"form":form})         
    
    def post(self,request):
        form=LoginForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            user=authenticate(username=cd["mobile_number"],password=cd["password"])
            if user:
                next_url=request.GET.get("next")
                login(request,user)
                if next_url:
                    messages.success(request,"با موفقیت وارد شدید!","success")
                    return redirect(next_url)
                else:
                    messages.success(request,"با موفقیت وارد شدید!","success")
                    return redirect("main:index")
            else:
                messages.error(request,"همچین کاربری وجود ندارد یا رمز عبور اشتباه می باشد ","danger")
                return redirect("main:index")
        else:
            messages.error(request,"فرم معتبر نمی باشد ","danger")
            return redirect("accounts:login")
        
#-----------------------------------------------------------------------------

#برای خارج شدن کاربر
def logout_user(request):
    logout(request)
    return redirect("main:index")
       
#-----------------------------------------------------------------------------      
#برای فراموشی رمز عبور 

class ForgotPassword(View):
    def get(self,request):
        form=ForgotForm()
        
        return render(request,"accounts/forgot_password.html",{"form":form})
    
    def post(self,request):
        form=ForgotForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data 
            request.session["user_session"]={
                "mobile_number":cd["mobile_number"],
            }
            try:
                user=get_object_or_404(Customuser,mobile_number=cd["mobile_number"])
                if user:
                    user.active_code=create_random_code(5)
                    user.save()
                    messages.success(request,"لطفا کد ارسالی را وارد کنید ","success")
                    return redirect("accounts:verify_user")
            except:
                
                messages.error(request,"همچین کاربری قبلا ثبت نام نکرده است !","danger")
                return redirect("accounts:register")
        else:
            messages.error(request,"فرم معتبر نمی باشد","danger")
            return redirect("accounts:forgot_password")
            


#-----------------------------------------------------------------------------      

#برای اعبار سنجی 
class Verify_user(View):
    def get(self,request):  
        form=Verify_Form()
        return render(request,"accounts/verify_user.html",{"form":form})
    
    def post(self,request):
        form=Verify_Form(request.POST)
        if form .is_valid():
            cd=form.cleaned_data
            user_session=request.session["user_session"]
            user=get_object_or_404(Customuser,mobile_number=user_session["mobile_number"])
            if user.active_code==cd["acitve_code"]:
                user.active_code=create_random_code(5)
                user.save()
                messages.success(request,"کد فعالسازی معتبر می باشد ","success")
                return redirect("accounts:change_password")
            else:
                messages.error(request,"کد فعالسازی معتبر نمی باشد")
                return redirect("accounts:verify_user")
            
        else:
            messages.error(request,"فرم معتبر نمی باشد ","danger")
            return redirect("accounts:register")            
        
      
             
     
#-----------------------------------------------------------------------------            
#برای تغییر رمز عبور پس از احراز هویت 

class Change_Password(View):
    def get(self,request):
        form=ChangePassForm()
        return render(request,"accounts/change_password.html",{"form":form})    
    
    def post(self,request):
        form=ChangePassForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            user_session=request.session["user_session"]
            user=Customuser.objects.get(mobile_number=user_session["mobile_number"])
            if cd["password"]==cd["re_password"]:
                user.set_password(cd["password"])
                user.save()
                messages.success(request,"رمز عبور با موفقیت تغییر یافت ","success")
                return redirect("accounts:login")
            else:
                messages.error(request,"رمز عبور و تکرار ان باهم برابر نیست ","danger")
                return redirect("accounts:change_password")
        else:
            messages.error(request,"فرم نامعتبر است ","danger")
            return redirect("accounts:change_password")
                 

#---------------------------------------------------------------------------------------------------------------------------


#از این به بعد برای پنل کاربری است 




#---------------------------------------------------------------------------------------------------------------------------

#برای داشبورد 
class Dashboard(LoginRequiredMixin,View):
    def get(self,request):
        user=request.user
        try:
            customer=get_object_or_404(Customer,user=user)
            ress=Reservation.objects.filter(Q(customer=customer)).order_by("-register_date")[:8]
            pending_res_count=Reservation.objects.filter(Q(customer=customer) & Q(status="pending")).count()
            completed_res_count=Reservation.objects.filter(Q(customer=customer) & Q(status="completed")).count()
            
            context={
                "ress":ress,
                "customer":customer,
                "pending_res_count":pending_res_count,
                "completed_res_count":completed_res_count
            }

        except:
            context={
                "pending_res_count":0,
                "completed_res_count":0
                
            }
        
        return render(request,"accounts/dashboard.html",context)


#-----------------------------------------------------

#برای پروفایل
class Peofile(LoginRequiredMixin,View):
    def get(self,request):
        user=request.user
        try:
            customer=get_object_or_404(Customer,user=user)
            
            context={
                "address":customer.address,
                "user":user   
            }
        except:
            context={
                "user":user,
            }
        
        
        
        
        return render(request,"accounts/profile.html",context)
    
#-----------------------------------------------------
#برای رزرو های من 

class My_Reservations(View):
    def get(self,request):
        user=request.user
        try:
            customer=get_object_or_404(Customer,user=user)
            ress=Reservation.objects.filter(Q(customer=customer)).order_by("-register_date")[:8]

            
            context={
                "ress":ress,
                "customer":customer,
            }

        except:
            context={
                
            }
        return render(request,"accounts/my_res.html",context)


#-----------------------------------------------------
#برای لغو رزرو 

def delete_res(request,code):
    res=Reservation.objects.get(res_code=code)
    if res.status!="completed":
        res.status="cancelled"
        res.save()
        messages.success(request,'رزرو شما با موفقیت لغو شد .',"success")
    else:
        messages.error(request,"به دلیل اینکه رزرو در مرحل انجام شده قرار دارد امکان لغو ان وجود ندارد.","danger")
    
    
    return redirect("accounts:my_res")

#-----------------------------------------------------
#برای افزودن هتل توسط کابر

class Add_Hotel_BY_User(LoginRequiredMixin,View):
    def get(self,request):        
        return render(request,"accounts/add_hotel_user.html")

    def post(self,request):
        user=request.user
        khdamat_listid=request.POST.getlist("khdamats")
        hotel_name=request.POST.get("hotel_name")
        room_count=request.POST.get("room_count")
        city_name=request.POST.get("city")
        city_name_strip=city_name.strip()
        address=request.POST.get("address")
        description=request.POST.get("description")
        star=request.POST.get("star")
        agree=request.POST.get("agree")
        try:
            city=City.objects.get(city_name=city_name_strip)
        except:
            messages.error(request,"شهر مورد نظر وجود ندارد .","danger")
            return redirect("accounts:add_hotel")
        if agree=="agree":
            hotel=Hotel.objects.create(
                hotel_name=hotel_name,
                count_of_livingrooms=room_count,
                address=address,
                descriptions=description,
                star=star,
                is_active=False,
                city=city,
                by_user=True,
                user=user
                
            )
            messages.success(request,"هتل باموفقیت ثبت شد پس از بررسی به حالت فعال تبدیل می شود ","success")
            return redirect("accounts:add_hotel")
        
        else:
            messages.error(request,"لطفا با شرایط خدمات و سیاست حفظ حریم خصوصی موافقت کنید.","danger")
            return redirect("accounts:add_hotel")

#-----------------------------------------------------

def get_khadamat(request):
    khadmats = Khdamat.objects.values('title').annotate(id=Min('id'))
    khadmats = Khdamat.objects.filter(id__in=[item['id'] for item in khadmats])[:5]
    return render(request,"accounts/get_khadamat.html",{"khadmats":khadmats})

#-----------------------------------------------------

#برای نمایش لیست من 
class My_List(View):
    def get(self,request):
        user=request.user
        hotels=Hotel.objects.filter(user=user,by_user=True)[:8]

        return render(request,"accounts/my_list.html",{"hotels":hotels})


#-----------------------------------------------------

#برای حذف از نمایش از لیست من 
def delete_from_mylist(request,slug):
    user=request.user
    hotel=get_object_or_404(Hotel,slug=slug)
    if hotel.by_user==True and hotel.user==user:
        hotel.delete()
        messages.success(request,"با موفقیت حذف شد")
    else:
        messages.error(request,"این هتل توانایی حذف شدن را ندارد .")
        
    
    
    return redirect("accounts:my_list")

#-----------------------------------------------------


#برای نمایش علاقه مندی ها 
class Show_Wishlist(LoginRequiredMixin,View):
    def get(self,request):
        hotels=Favorite.objects.filter(Q(favorite_user=request.user)&Q(hotel_room=None))
        return render(request,"accounts/wishlist.html",{"hotels":hotels})



#-----------------------------------------------------

#حذف از علاقه مندی ها 
def delete_from_wishlist(request,slug):
    hotel=get_object_or_404(Hotel,slug=slug)
    fav=Favorite.objects.get(Q(hotel=hotel)&Q(favorite_user=request.user)).delete()
    messages.success(request,"با موفقیت از لیست علاقه ندی ها حذف شد .","success")
    return redirect('accounts:show_wishlist')
#-----------------------------------------------------

#برای تنظیمات در پنل کاربری 
class Setting(LoginRequiredMixin,View):
    def get(self,request):
        user=request.user
        try:
            customer=Customer.objects.get(user=user)
            initial_dict={
                "name":user.name,
                "family":user.family,
                "email":user.email,
                "mobile_number":user.mobile_number,
                "address":customer.address
            }
        except:
            initial_dict={
                "name":user.name,
                "family":user.family,
                "email":user.email,
                "mobile_number":user.mobile_number,
            }          
        form=SettingForm(initial=initial_dict)

        return render(request,"accounts/setting.html",{"form":form})

    def post(self,request):
        user=request.user
        form=SettingForm(request.POST)
        if form.is_valid():
            cd=form.cleaned_data
            try:
                customer=get_object_or_404(Customer,user=user)
                customer.phone_numbe=cd["mobile_number"]
                customer.address=cd["address"]
                customer.save()          
                user.name=cd["name"]
                user.family=cd["family"]
                user.email=cd["email"]
                user.mobile_number=cd['mobile_number']
                user.save()
                messages.success(request,"اطلاعات با موفقیت تغییر کرد.")
                return redirect("accounts:setting")
            except:
                user.name=cd["name"]
                user.family=cd["family"]
                user.email=cd["email"]
                user.mobile_number=cd['mobile_number']
                user.save()
                messages.success(request,"اطلاعات با موفقیت تغییر کرد.")
                return redirect("accounts:setting")
        else:
            messages.error(request,"فرم نامعتبر است .","danger")
            return redirect("accounts:setting")
        
                  



#-----------------------------------------------------








