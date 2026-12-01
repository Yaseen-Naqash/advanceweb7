from django.shortcuts import render
from .models import Product, Category,Banner
# Create your views here.

def home(request):

    categories = Category.objects.all()
    products = Product.objects.all()
    banner = Banner.objects.get(active = True)



    context = {
        'products': products,
        'categories': categories,
        'banner': banner,
    }
    return render(request, 'home.html', context)


def product(request):

    context = {

    }
    return render(request, 'product.html', context)
