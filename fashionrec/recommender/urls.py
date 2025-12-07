from django.urls import path

from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_user, name='register'),
path('login/', auth_views.LoginView.as_view(
    template_name='recommender/login.html',
    redirect_authenticated_user=False,  # important: prevent auto redirect
), name='login'),

    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('dashboard/profile/', views.user_profile, name='profile'),
    path('recommend/', views.recommend_clothes, name='recommend'),
    path('trending/', views.trending_styles, name='trending'),
     path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/clear/', views.clear_cart, name='clear_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
     path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    
]
