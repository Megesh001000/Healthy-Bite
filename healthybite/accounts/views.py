from django.shortcuts import redirect, render
from .forms import RegisterForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login,logout,authenticate
import random
from .forms import EmailOTPRequestForm,EmailOTPVerifyForm
from .models import EmailOTP
from django.core.mail import send_mail

def logIn(request):

    if request.method=="POST":
        identifier=request.POST.get("identifier")
        password=request.POST.get("password")
    

        user=authenticate(request,username=identifier,password=password)
        if user:
            login(request,user)
            messages.success(request,"Logged in Successfully")
            return redirect('/')
          
        else:
            messages.error(request, "Invalid username or password")

    return render(request,'accounts/login.html')

def register_v(request):
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please login.")
            return redirect('accounts:login')
        
    else:
            form=RegisterForm()
    return render(request,"accounts/register.html",{'form':form})

def logOut(request):
    logout(request)
    return redirect('/menu/')



def email_otp_login(request):
    if request.method=="POST":
        form=EmailOTPRequestForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data['email']
        
            try:
                user=User.objects.get(email=email)
            except User.DoesNotExist:
                form.add_error("email", "No account found with this email")
                return render(request,"account/emailotp_login.html",{form:form})
            
            otp=str(random.randint(100000,999999))
            EmailOTP.objects.filter(user=user).delete
            EmailOTP.objects.create(user=user,otp=otp)

            send_mail(
                    "Your HealthyBite Login OTP",
                    f"Your OTP is {otp}. It is valid for 5 minutes.",
                    None,
                    [email],
                )
            messages.success(request,"OTP Sended Successfully")
            
            request.session["otp_user_id"]=user.id
            return redirect("accounts:verify_otp")

    else:
        form = EmailOTPRequestForm()

    return render(request, "accounts/email_otp_login.html", {"form": form})


def verify_otp(request):
    user_id=request.session.get("otp_user_id")
    if not user_id:
        return redirect("accounts:login_otp")
    
    user=User.objects.get(id=user_id)

    if request.method=="POST":
        form=EmailOTPVerifyForm(request.POST)

        if form.is_valid():
            otp=form.cleaned_data["otp"]

            try:
                record=EmailOTP.objects.get(user=user,otp=otp)
                print("ok")
            except EmailOTP.DoesNotExist:
                form.add_error("otp", "Invalid OTP")
                return render(request, "accounts/email_otp_verify.html", {"form":form})
        
            if record.is_expired():
                record.delete()
                form.add_error("otp", "Invalid OTP")
                return render(request, "accounts/email_otp_verify.html", {"form":form})
            

            record.delete()
           
            login(request,user, backend='django.contrib.auth.backends.ModelBackend')
            
            print("done")
            return redirect("core:home")
           
        return render(request, "accounts/email_otp_verify.html", {"form": form})
    
    form = EmailOTPVerifyForm()
    return render(request, "accounts/email_otp_verify.html", {"form": form})
