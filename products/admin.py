from django.contrib import admin

from products.models import Product, Category, ProductDescription, Order

admin.site.register (Product)
admin.site.register (Category)
admin.site.register(ProductDescription)
admin.site.register(Order)

# Register your models here.



