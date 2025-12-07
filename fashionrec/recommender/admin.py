# recommender/admin.py
from django.contrib import admin
from .models import UserProfile, ClothingItem

admin.site.register(UserProfile)
admin.site.register(ClothingItem)
