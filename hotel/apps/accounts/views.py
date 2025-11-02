from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from .models import Customuser,Customer
from .forms import RegisterForm,LoginForm,ForgotForm
from django.contrib import messages
from utils import create_random_code
from django.contrib.auth import login,logout,authenticate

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


#-----------------------------------------------------------------------------      
      
             
            