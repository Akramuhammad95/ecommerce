# shop/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='shop-index'),
    path('product/<int:id>/', views.detail, name='shop-detail'),
    path('checkout/', views.checkout, name='shop-checkout'),
    # Add more paths as needed
]