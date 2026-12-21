from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email=forms.CharField(required=True)
    accept_terms=forms.BooleanField(
        required=True,
        label="I agree to the Terms & Conditions"
    )

    class Meta:
        model=User
        fields=["username","email","password1","password2",'accept_terms']


class EmailOTPRequestForm(forms.Form):
    email=forms.EmailField()

class EmailOTPVerifyForm(forms.Form):
    otp=forms.CharField(max_length=6)