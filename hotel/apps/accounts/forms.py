from django import forms
from .models import Customuser
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.core.exceptions import ValidationError
from django.forms import ModelForm



#--------------------------------------------------------------

class UsercreationForm(forms.ModelForm):
    password1=forms.CharField(label="رمزعبور",widget=forms.PasswordInput(),error_messages={"required":"این فیلد نمیتواند خالی باشد "})
    password2=forms.CharField(label="تکرار رمزعبور",widget=forms.PasswordInput(),error_messages={"required":"این فیلد نمیتواند خالی باشد "})


    class Meta:
        model=Customuser
        fields=["mobile_number","name","family","is_active","email","is_admin","is_superuser"]
        
    def clean_password1(self):
        pass1=self.cleaned_data["password1"]
        pass2=self.cleaned_data["password2"]
        if pass1 and pass2 and pass1!=pass2:
            raise ValidationError("رمز عبور و تکرار ان یکی نمیباشد ")
        
        return pass1
    
    

    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data["password2"])
        if commit:
            user.save()
        return user
    
#----------------------------------------------------------------
    
    
class UserChangeForm(forms.ModelForm):
    password=ReadOnlyPasswordHashField()
    class Meta:
        model=Customuser
        fields=["mobile_number","is_active","password","name","family","email","is_admin","is_superuser"]
#----------------------------------------------------------------

#برای فرم ثبت نام 

class RegisterForm(forms.Form):
    mobile_number=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"شماره تلفن را وارد کنید","type":"text"}))
    email=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"ایمیل را وارد کنید ",'type':"email"}))
    password=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"رمز عبور را وارد کنید ","type":"password"}))
    re_password=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"تکرار رمز عبور را وارد کنید ","type":"password"}))

    
    def clean(self):
        cleaned_data = super().clean()
        pass1 = cleaned_data.get("password")
        pass2 = cleaned_data.get("re_password")

        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError("رمز عبور و تکرار آن یکسان نیست")

        return cleaned_data

#----------------------------------------------------------------
#برای صفحه ورود 

class LoginForm(forms.Form):
    mobile_number=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"شماره تلفن را وارد کنید","type":"text"}))
    password=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"رمز عبور را وارد کنید ","type":"password"}))


#----------------------------------------------------------------

#برای فرم فراموشی رمز عبور 
class ForgotForm(forms.Form):
    mobile_number=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"شماره تلفن را وارد کنید","type":"text"}))
    

#----------------------------------------------------------------
#فرم اعتبار سنجی 
class Verify_Form(forms.Form):
    acitve_code=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"کد فعالسازی را وارد کنید ","type":"text"}))
    

#----------------------------------------------------------------
#فرم تغییر رمز 

class ChangePassForm(forms.Form):
    password=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"رمز عبور را وارد کنید ","type":"password"}))
    re_password=forms.CharField(label="",widget=forms.PasswordInput(attrs={"class":"form-control","placeholder":"تکرار رمز عبور را وارد کنید ","type":"password"}))

    def clean(self):
        cleaned_data = super().clean()
        pass1 = cleaned_data.get("password")
        pass2 = cleaned_data.get("re_password")

        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError("رمز عبور و تکرار آن یکسان نیست")

        return cleaned_data

#----------------------------------------------------------------

#برای تنظیمات در پنل کاربری 
class SettingForm(forms.Form):
    name=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"نام کوچک","type":"text"}))
    
    family=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"نام خانوادگی ","type":"text"}))
    
    email=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"ایمیل","type":"text"}))
   
    mobile_number=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"شماره موبایل","type":"text"}))

    address=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"آدرس ","type":"text"}))


#----------------------------------------------------------------
