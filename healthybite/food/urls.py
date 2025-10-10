from django.urls import path
from . import views
app_name='food'
urlpatterns = [
    path('menu/', views.menu, name='menu'),
    path('food/<slug:slug>/', views.food_detail, name='food_detail'),
    path('categories/', views.category_list, name='category-list'),
    path('order/<slug:slug>/',views.place_order,name='place_order'),
    path('order/success',views.order_success,name='order_success'),
    path('my_orders/',views.my_orders,name='my_orders')
    
]
