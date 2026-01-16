from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from django.contrib.auth.models import User

# from .models import FoodItem

class FoodCategory(models.Model):
    name=models.CharField( max_length=50)
    image=models.ImageField(upload_to='category_images/',null=True,blank=True)
    img_url=models.URLField(max_length=500,null=True,blank=True)
    desription=models.TextField(blank=True)
    def __str__(self):
        return self.name
    
class FoodItem(models.Model):
        name=models.CharField(max_length=150)
        slug=models.SlugField(unique=True,null=False,blank=True)
        description=models.TextField(blank=True)
        price=models.DecimalField(max_digits=6,decimal_places=0)
        image=models.ImageField(upload_to='food_image/',null=True,blank=True) 
        image_url=models.URLField(max_length=500,null=True,blank=True)
        category=models.ForeignKey(FoodCategory,on_delete=models.SET_NULL,null=True)
        created_at=models.DateTimeField(auto_now_add=True)
        available = models.BooleanField(default=True)

        def save(self,*args, **kwargs):
             if not self.slug:
                self.slug=slugify(self.name)
                super().save(*args,**kwargs )

           


        def get_image(self):
             if self.image:
                return self.image.url
             elif self.image_url:
                  return self.image_url
             else:
                  return self.name
             

        def save(self,*args, **kwargs):
             self.slug=slugify(self.name)
             super().save(*args, **kwargs)

        def __str__(self):
             return self.name
class Order(models.Model):
     STATUS_CHOICES=[
          ('Pending','Pending'),
          ('Preparing','Preparing'),
          ('Out for Delivery',"Out for Deliveruy"),
          ('Dellivered','Delivered'),
          ('Cancelled','Cancelled')
     ]
     PAYMENT_STATUS_CHOICES=[
          ('PENDING','Pending'),
          ('PAID','Paid'),
          ('FAILED','Failed')
     ]

     food_item=models.ForeignKey("Fooditem", on_delete=models.CASCADE)
     customer_name=models.CharField(max_length=200,)
     address=models.TextField()
     phone_number=models.CharField(max_length=15)
     quantity=models.PositiveIntegerField(default=1)
     ordered_at=models.DateTimeField(default=timezone.now)
     email=models.EmailField(max_length=100,null=True,blank=True)
     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
     payment_status=models.CharField(max_length=10,choices=PAYMENT_STATUS_CHOICES,default='PENDING')
     payment_method=models.CharField(max_length=20,blank=True,null=True)
     payment_reference=models.CharField(max_length=100,blank=True,null=True)
     paid_at=models.DateField(blank=True,null=True)
     def total_price(self):
          return self.food_item.price * self.quantity
     def __str__(self):
          return f"Order for {{self.food_item.name}} by {{self.customer.name}}"
     

class Food(models.Model):
     name=models.CharField(max_length=100)
     price=models.DecimalField(max_digits=6, decimal_places=2)


     def __str__(self):
         return self.name
     