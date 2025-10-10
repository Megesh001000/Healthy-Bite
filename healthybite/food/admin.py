from django.contrib import admin


from .models import FoodItem, FoodCategory,Order

# admin.site.register(FoodItem)
# admin.site.register(FoodCategory)
# admin.site.register(Order)

@admin.register(FoodCategory)


class FoodCategoryAdmin(admin.ModelAdmin):
        list_display=['name']
@admin.register(FoodItem)
class FoodItemadmin(admin.ModelAdmin):
        list_display=['name','category','price','available']
        list_filter=['category','available']
        search_fields=['name','description']
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
        list_display=['food_item','customer_name','phone_number','email','quantity','ordered_at']
        search_fields=['customer_name','phone_number','email']
        list_filter=['ordered_at']