from django.core.management.base import BaseCommand
from food.models import FoodItem,FoodCategory 
from typing import Any
import random

from food.models import FoodItem, FoodCategory

cat = FoodCategory.objects.get(name="South Indian")

FoodItem.objects.create(
    name="Rava Dosa",
    description="Crispy dosa made with semolina",
    nutrients="Carbs, Fiber, Iron",
    price=60.00,
    category=cat,
    image_url="https://upload.wikimedia.org/wikipedia/commons/6/6c/Rava_Dosa.jpg"
)
