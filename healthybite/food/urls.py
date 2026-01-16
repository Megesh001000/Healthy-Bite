from django.urls import path
from . import views
app_name='food'
urlpatterns = [
    path('menu/', views.menu, name='menu'),
    path('food/<slug:slug>/', views.food_detail, name='food_detail'),
    path('categories/', views.category_list, name='category-list'),
    path('order/<slug:slug>/',views.place_order,name='place_order'),
    path('order/success/',views.order_success,name='order_success'),
    path('my_orders/',views.my_orders,name='my_orders'),

    path("order/<int:order_id>/payment/",views.payment_page,name="payment_page"),
    path("order/<int:order_id>/payment/verify/",views.verify_payment,name="verify_payment"),
    path("order/payment/success/",views.payment_success,name="payment_success"),
    path("order/payment/failed/",views.payment_failed,name="payment_failed"),
    path("order/delete/<int:order_id>/",views.delete_order,name="delete_order")
]
