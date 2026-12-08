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


def product(request,pk):
    print(pk)



    product = Product.objects.get(id=pk)

    context = {
        'product':product,



    }
    return render(request, 'product.html', context)



def login_page(request):



    return render(request, 'login.html')

def register_page(request):



    return render(request, 'register.html')