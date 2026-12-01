
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from base.views import  home, product

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('product/<int:pk>/',product, name='product_url')


]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)