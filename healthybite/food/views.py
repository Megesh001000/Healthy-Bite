

from django.http import HttpResponse,Http404

from .models import Food, FoodCategory,FoodItem

from django.shortcuts import get_object_or_404
# views.py

from django.shortcuts import render, get_object_or_404,redirect
from .models import FoodItem, FoodCategory,Order
from django.core.paginator import Paginator
from django.contrib import messages
from .forms import OrderForm
from django.contrib.auth.decorators import login_required

def menu(request):
    category_id = request.GET.get('category')
    if category_id:
        foods = FoodItem.objects.filter(category_id=category_id)
    else:
        foods = FoodItem.objects.all()
    
    paginator = Paginator(foods, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = FoodCategory.objects.all()
    search_query = request.GET.get('q')
    if search_query:    
        foods = foods.filter(name__icontains=search_query)


    return render(request, 'food/menu.html', {
        'page_obj': page_obj,
        'categories': categories
    })

def food_detail(request, slug):
    food = get_object_or_404(FoodItem, slug=slug)
    return render(request, 'food/food_detail.html', {'food': food})



def category_list(request):
    categories = FoodCategory.objects.all()
    return render(request, 'food/category_list.html', {'categories': categories})


def  place_order(request,slug):
    # form=OrderForm()
    food_item=Food
    food=get_object_or_404(FoodItem,slug=slug)
    if request.method == 'POST':
        form= OrderForm(request.POST)
        if form.is_valid():
           order =form.save(commit=False)
           order.food_item=food
           if request.user.is_authenticated:
                order.user=request.user
                order.save()
           messages.success(request,'Your Order is Placed Successfully')
           return redirect('food:order_success')
    else:
            form=OrderForm()
    return render(request,'food/place_order.html',{'form':form,'food':food})

def order_success(request):
    return render(request,'food/order_success.html')

@login_required
def my_orders(request):
    orders=Order.objects.filter(user=request.user).order_by('-ordered_at')
    return render(request,'food/my_orders.html',{'orders':orders})