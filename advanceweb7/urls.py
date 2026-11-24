
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from base.views import testFunction, home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/', testFunction),
    path('', home)
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)