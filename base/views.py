from django.shortcuts import render
from .models import Product, Category
# Create your views here.

def home(request):



    products = Product.objects.all()
    context = {
        'products': products
    }

    return render(request, 'home.html', context)


def product(request):

    if True:{

    }



    context = {
        'test': 12,
        'test2' : True,
        'list': ['orange', 'apple', 'cherry']
    }
    return render(request, 'product.html', context)
