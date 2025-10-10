from django.shortcuts import render,redirect

from django.http import HttpResponse,Http404
from django.urls import reverse
# Create your views here.
def home(request):
    return render(request,'core/home.html')
def about(request):
    return render(request,"core/about.html")
def contact(request):
    return render(request,"core/contact.html")