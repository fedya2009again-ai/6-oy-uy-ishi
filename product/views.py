from django.shortcuts import render
from .models import Category, Product

def all_product(request):
    products = Product.objects.all()
    categorys = Category.objects.all()
    context = {
        'products':products,
        'categorys':categorys
    }
    return render(request, 'product/all_product.html', context)

def books_by_category(request, category_id):
    categorys = Category.objects.all()
    products = Product.objects.filter(category_id=category_id)
    context = {
        'products': products,
        'categorys': categorys
    }
    return render(request, 'product/all_product.html', context)

def one_product(request, product_id):
    product = Product.objects.get(id=product_id)
    context = {
        'product':product
    }
    return render(request, 'product/detail.html', context)





