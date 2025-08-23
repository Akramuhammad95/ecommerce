from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order # Assuming Order is defined in models.py
from .forms import CheckoutForm
from django.core.paginator import Paginator

def index(request):
    product_objects = Products.objects.all()
    item_name = request.GET.get('item_name')
    if item_name:
        product_objects = product_objects.filter(title__icontains=item_name)

    paginator = Paginator(product_objects, 8)  # بدل 4 خلتها 8
    page = request.GET.get('page')
    product_objects = paginator.get_page(page)

    return render(request, 'shop/index.html', {'product_objects': product_objects})

def detail(request, id):
    product_object = get_object_or_404(Products, id=id)
    return render(request, 'shop/detail.html', {'product_object': product_object})

def checkout(request):
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')  # بعد الطلب يرجع للهوم
    else:
        form = CheckoutForm()
    return render(request, 'shop/checkout.html', {'form': form})
