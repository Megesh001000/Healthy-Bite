from .models import Order
from django import forms


class OrderForm(forms.ModelForm):
    class Meta:
        model=Order
        fields=['customer_name','address','phone_number','quantity']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }