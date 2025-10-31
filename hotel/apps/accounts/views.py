from django.shortcuts import render
from django.views import View
from .models import Customuser,Customer

#--------------------------------------------------------------
#برای ثبت نام 


class RegisterView(View):
    def get(self,request):
        
        return render(request,"accounts/register.html")

