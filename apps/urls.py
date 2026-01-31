from django.contrib import admin
from django.urls import path, include

from apps.views import ProductListAPicView, CartItemListAPIView, UserRegisterAPIView

urlpatterns = [
    path('products',ProductListAPicView.as_view()),
    path('cards',CartItemListAPIView.as_view()),
    path('auth',UserRegisterAPIView.as_view()),
]
