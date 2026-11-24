from django.contrib import admin
from .models import Product, ProductImage, Category, Banner
# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    search_fields = ['title', 'description']
    list_filter = ['isStock']
    list_display = ['title', 'price', 'quantity', 'rating']
    # readonly_fields = []
    # exclude = []
    # tabular inline
    pass
admin.site.register(Product, ProductAdmin)

admin.site.register(ProductImage)

admin.site.register(Category)
admin.site.register(Banner)