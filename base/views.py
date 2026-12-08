from django.shortcuts import render, redirect
from .models import Product, Category,Banner
from django.contrib.auth import login, logout, authenticate
# Create your views here.

def home(request):
    q = request.GET.get('q') if request.GET.get('q')!=None else ''
    min = request.GET.get('min_price')
    max = request.GET.get('max_price')
    sort= request.GET.get('sort')
    category_id = request.GET.get('category')

    if sort == 'cheapest':
        sort = 'price'
    elif sort == 'newest': 
        sort = '-created'
    elif sort == 'most_expensive': 
        sort = '-price'
    else:
        sort = '-price'
    products = Product.objects.filter(title__icontains=q).order_by(sort)
    if not category_id == 'all':      
        products = products.filter(category=category_id)
    if min:
        products.filter(price__gte=min)
    if max:
        products.filter(price__lte=max)
    sort = request.GET.get('sort')
    categories = Category.objects.all()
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

    username = request.POST.get('username')
    print(username)
    password = request.POST.get('password')
    print(password)

    user = authenticate(username = username, password = password)
    print(user)
    if user:
        login(request, user)
        return redirect('home_url')

    else:
        pass


    return render(request, 'login.html')

def register_page(request):

    return render(request, 'register.html')