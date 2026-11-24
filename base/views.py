from django.shortcuts import render
from .models import Product, Category, Banner
# Create your views here.
def testFunction(request):





    context = {
        'name': 'reza',
        'age': 18,
        'isStaff': True,
        'passedCourses': ['java', 'python', 'Kotlin', 'WordPress'],
        'scores' : {
            'java': 18,
            'python': 20,
            'Kotlin': 16,
            'WordPress': 20,
        }
    }

    return render(request, 'test.html', context)


def home(request):

    products = Product.objects.all()
    categories = Category.objects.all()

    banner = Banner.objects.all().last()
    

    context = {
        'products': products,
        'categories': categories,
        'banner':banner,
    }
    
    return render(request, 'home.html', context)