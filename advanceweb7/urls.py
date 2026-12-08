
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from base.views import  home, product, login_page, register_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home_url'),
    path('product/<int:pk>/',product, name='product_url'),
    path('login/', login_page, name='login_url'),
    path('register/', register_page, name='register_url'),



]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)