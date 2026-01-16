

from django.http import HttpResponse,Http404

from .models import Food, FoodCategory,FoodItem,Order


from django.shortcuts import render, get_object_or_404,redirect

from django.core.paginator import Paginator
from django.contrib import messages
from .forms import OrderForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q

import uuid
from django.utils import timezone
from django.views.decorators.http import require_POST
def menu(request):
    categories = FoodCategory.objects.all()
    category_id = request.GET.get('category')
    foods=FoodItem.objects.all()
    search_query = request.GET.get('search')
    if search_query:  
        search_query=search_query.strip()
        if len(search_query)>2:
        
            foods = foods.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
    if category_id:
        foods = FoodItem.objects.filter(category_id=category_id)
      
    
    foods=foods.order_by('name')
    
    paginator = Paginator(foods, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
  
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

@login_required
def  place_order(request,slug):
    # form=OrderForm()
    food_item=Food
    food=get_object_or_404(FoodItem,slug=slug)
    if request.method == 'POST':
        form= OrderForm(request.POST)
        if form.is_valid():
           order =form.save(commit=False)
           order.food_item=food
           order.payment_success="Pending"
           if request.user.is_authenticated:
                order.user=request.user
                order.save()
        #    messages.success(request,'Your Order is Placed Successfully')
           return redirect('food:payment_page',order_id=order.id)
    else:
            form=OrderForm()
    return render(request,'food/place_order.html',{'form':form,'food':food})
@login_required
def order_success(request):
    return render(request,'food/order_success.html')

@login_required
def my_orders(request):
    orders=Order.objects.filter(user=request.user).order_by('-ordered_at')
    return render(request,'food/my_orders.html',{'orders':orders})


@login_required

def payment_page(request,order_id):
    order=get_object_or_404(Order,id=order_id,user=request.user)

    # if order.payment_status != 'PENDING':
    #     return redirect("food:my_orders")
    if order.payment_status=="PAID":
        return redirect("food:my_orders")
    if order.payment_status == "FAILED":
        order.payment_status = "PENDING"
        order.save()
    
    return render(request,"food/payment_page.html",{'order':order})


@login_required
@require_POST

def verify_payment(request,order_id):
    order=get_object_or_404(Order, id=order_id,user=request.user)

    if order.payment_status != "PENDING":
        messages.warning(request,"Payment is Pending")
        return redirect("food:my_orders")
    
    payment_result=request.POST.get("payment_result")

    if payment_result=="success":
      
        order.payment_status="PAID"
       
        order.payment_method="DUMMY"
     
        order.payment_reference=str(uuid.uuid4())

        order.paid_at=timezone.now()

        order.save()
        messages.success(request,"Payment Success")
        return redirect("food:payment_success")
    
    else:
        order.payment_status="FAILED"
      

        order.save()
        
    

 

    return redirect("food:payment_failed")
    

def payment_success(request):
    return render(request,"food/payment_success.html")
def payment_failed(request):
    return render(request,"food/payment_failed.html")


@login_required
@require_POST
def delete_order(request,order_id):
    order=get_object_or_404(Order,id=order_id,user=request.user)

    if order.payment_status=="PAID":
        return redirect("food:my_orders")
    
    order.delete()
    return redirect("food:my_orders")