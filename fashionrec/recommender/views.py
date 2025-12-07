from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import random
from .forms import RegisterForm, UserProfileForm
from .models import UserProfile, ClothingItem
from django.conf import settings
from django.db import IntegrityError
from django.contrib import messages
import joblib
import numpy as np
import os
from .utils import detect_body_shape 
from sklearn.preprocessing import LabelEncoder
from .models import CartItem, FashionProduct
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # To locate ml_model folder


def get_trending_products():
    return [
        {
            "id": 1,
            "display_name": "Men's Summer Shirt",
            "gender": "Men",
            "usage": "Casual",
            "season": "Summer",
            "image": "https://i5.walmartimages.com/seo/POTETI-Mens-Summer-Shirts-Hawaiian-Beach-Tropical-Short-Sleeve-Casual-Button-up-Shirts-Tops_1ca24ae3-fe7b-41dc-bd37-98768d9cb0ce.6f86594a7688b78d9f61bf90a85f3b72.jpeg"
        },
        {
            "id": 2,
            "display_name": "Women's Party Gown",
            "gender": "Women",
            "usage": "Party",
            "season": "All",
            "image": "https://tse1.mm.bing.net/th/id/OIP.cI1pZ3AO59ZhfDi7rRLDMgHaJw?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
        },
         {
         "id": 3,
        "display_name": "Kids' Winter Jacket",
        "gender": "Kids",
        "usage": "Casual",
        "season": "Winter",
        "image": "https://tse3.mm.bing.net/th/id/OIP.aOk3LdVGr9QrSq7YEsqNowHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
         "id": 4,
        "display_name": "Men's Formal Blazer",
        "gender": "Men",
        "usage": "Formal",
        "season": "All",
        "image": "https://i.pinimg.com/originals/52/e5/4f/52e54f677e59bfe85d725d8385900481.jpg"
    },
    {
         "id": 5,
        "display_name": "Women's Sportswear",
        "gender": "Women",
        "usage": "Sport",
        "season": "Summer",
        "image": "https://tse4.mm.bing.net/th/id/OIP.nPlvhgNzplYZYLq2VBDDSgHaLH?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
         "id": 6,
        "display_name": "Kids' Casual T-shirt",
        "gender": "Kids",
        "usage": "Casual",
        "season": "Summer",
        "image": "https://tse4.mm.bing.net/th/id/OIP.xpnih55DFy88ZZeFbgB_oQHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
         "id": 7,
        "display_name": "Men's Winter Coat",
        "gender": "Men",
        "usage": "Winterwear",
        "season": "Winter",
        "image": "https://tse3.mm.bing.net/th/id/OIP.29IFKHxoc0RWF5Kd2BsiaQHaIh?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
         "id": 8,
        "display_name": "Women's Spring Dress",
        "gender": "Women",
        "usage": "Casual",
        "season": "Spring",
        "image": "https://i.pinimg.com/originals/2d/2d/a4/2d2da4dc6cf9d5ebad3cce80fbfb36c7.jpg"
    },
    {
         "id": 9,
        "display_name": "Kids' Party Wear",
        "gender": "Kids",
        "usage": "Party",
        "season": "All",
        "image": "https://tse1.mm.bing.net/th/id/OIP.B0ym1puQv_XUtd0rUjXBsQHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    },
    {
         "id": 10,
        "display_name": "Men's Traditional Kurta",
        "gender": "Men",
        "usage": "Traditional",
        "season": "All",
        "image": "https://i.pinimg.com/originals/47/32/a2/4732a267ca933a8d0b454c8da2e9a2c8.jpg"
    },
    {
         "id": 11,
        "display_name": "Women's Saree",
        "gender": "Women",
        "usage": "Traditional",
        "season": "All",
        "image": "https://i.pinimg.com/originals/80/e7/bc/80e7bca43b46fd42da51525cd44c6030.jpg"
    },
    {
         "id": 12,
        "display_name": "Kids' Autumn Hoodie",
        "gender": "Kids",
        "usage": "Winterwear",
        "season": "Autumn",
        "image": "https://tse2.mm.bing.net/th/id/OIP.QzL6rOB6AQguKQ59myB9kQHaJQ?r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
    }
]




def home(request):
    return render(request, 'recommender/home.html')

def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST, request.FILES)

        if form.is_valid() and profile_form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()

            messages.success(request, 'Registration successful. Please login.')
            return redirect('login')
        else:
            # Print form errors to console for debugging
            print("Form errors:", form.errors)
            print("Profile form errors:", profile_form.errors)
            messages.error(request, 'Please correct the errors in the form.')
    else:
        form = RegisterForm()
        profile_form = UserProfileForm()

    return render(request, 'recommender/register.html', {'form': form, 'profile_form': profile_form})



@login_required
def user_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    valid_genders = ['Men', 'Women']
    valid_categories = ['Casual', 'Formal', 'Party', 'Sport']


    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)

            uploaded_image = request.FILES.get('body_image')
            if uploaded_image:
                profile.body_image = uploaded_image
                profile.save()

                image_path = os.path.join(settings.MEDIA_ROOT, profile.body_image.name)
                if os.path.exists(image_path):
                    messages.info(request, "🧠 Detecting body type...")
                    try:
                        shape = detect_body_shape(image_path)
                        shape_clean = shape.strip().title()
                        profile.body_type = shape_clean

                        if shape_clean.lower() != "unknown":
                            messages.info(request, f"👕 Detected body shape: {shape_clean}")
                        else:
                            messages.warning(request, "⚠️ Could not detect body shape.")
                    except Exception as e:
                        print(f"[Body Shape Detection Error] {e}")
                        messages.warning(request, "⚠️ Could not detect body shape.")
                else:
                    messages.warning(request, "⚠️ Uploaded image not found.")

            profile.save()
            messages.success(request, "✅ Profile updated successfully!")
            return redirect('recommend')
        else:
            messages.error(request, "❌ Please correct the errors.")
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'recommender/profile.html', {
        'form': form,
        'profile': profile,
        'categories': valid_categories,
        'genders': valid_genders
    })



@login_required
def recommend_clothes(request):
    try:
        profile = request.user.userprofile

        # Ensure profile is filled
        if not all([profile.age, profile.gender, profile.body_type]):
            messages.error(request, "⚠️ Please complete your profile.")
            return redirect('profile')

        # Prepare clean values
        gender = profile.gender.strip().lower()
        body_type = profile.body_type.strip().lower()

        image_dir = os.path.join(
            settings.BASE_DIR, 'recommender', 'static', 'dataset', 'images', gender, body_type
        )

        if not os.path.exists(image_dir):
            messages.error(request, f"⚠️ No images found for {gender.title()} with body type {body_type.title()}.")
            return redirect('profile')

        image_files = [
            f'dataset/images/{gender}/{body_type}/{f}'
            for f in os.listdir(image_dir)
            if f.lower().endswith(('.jpg', '.jpeg', '.png'))
        ]

        if not image_files:
            messages.error(request, f"⚠️ No suitable outfits found for {body_type.title()}.")
            return redirect('profile')

        # Generate dummy metadata
        def fake_price():
            return round(random.uniform(99, 199), 2)

        def fake_sale_price(price):
            discount = random.choice([10, 15, 20])
            return round(price * (1 - discount / 100), 2), discount

        def fake_rating():
            return round(random.uniform(3.5, 5.0), 1)

        outfit_data = []
        for file in image_files:
            price = fake_price()
            on_sale = random.choice([True, False])
            sale_price, discount = fake_sale_price(price) if on_sale else (None, 0)

            outfit_data.append({
                'image_name': file,
                'display_name': f'{body_type.title()} Style',
                'category': gender.title(),
                'season': 'All Season',
                'fit': 'Standard',
                'body_type': body_type.title(),
                'price': price,
                'on_sale': on_sale,
                'sale_price': sale_price,
                'sale_percent': discount,
                'is_new': random.choice([True, False]),
                'rating': fake_rating(),
            })

        return render(request, 'recommender/recommend.html', {'items': outfit_data})

    except Exception as e:
        print(f"[Recommendation Error] {e}")
        messages.error(request, f"❌ Recommendation failed: {str(e)}")
        return redirect('profile')




@login_required
def dashboard_view(request):
    return render(request, 'recommender/dashboard.html')




def recommended_products(request):
    products = FashionProduct.objects.filter(gender='Men', usage='Casual')[:20]
    return render(request, 'recommender/recommend.html', {'products': products})



def trending_styles(request):
    trending_products = get_trending_products()

    gender = request.GET.get('gender')
    category = request.GET.get('category')
    season = request.GET.get('season')

    filtered_products = [
        p for p in trending_products
        if (not gender or p['gender'] == gender) and
           (not category or p['usage'] == category) and
           (not season or p['season'] == season or season == 'All')
    ]

    return render(request, 'recommender/trending.html', {
        'products': filtered_products
    })

def add_to_cart(request, product_id):
    trending_products = get_trending_products()
    product = next((p for p in trending_products if p['id'] == product_id), None)

    if product:
        cart = request.session.get('cart', [])
        cart.append(product)
        request.session['cart'] = cart
        request.session.modified = True
    return redirect('trending')  # Or redirect to 'trending_page' if preferred


def view_cart(request):
    cart = request.session.get('cart', [])
    return render(request, 'recommender/cart.html', {'cart': cart})

def clear_cart(request):
    if request.method == 'POST':
        request.session['cart'] = []
    return redirect('view_cart')

def remove_from_cart(request, item_id):
    if request.method == 'POST':
        cart = request.session.get('cart', [])
        cart = [item for item in cart if item.get('id') != item_id]
        request.session['cart'] = cart
    return redirect('view_cart')