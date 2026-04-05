from django.contrib import admin

from .models import Inventory, Product, Warehouse,DistribtionCenter

# Register your models here.
admin.site.register(Product)
admin.site.register(Warehouse)
admin.site.register(Inventory)
admin.site.register(DistribtionCenter)