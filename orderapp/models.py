from django.db import models

from uuid import uuid4
from product_app.models import Product
from supplierapp.models import Supplier

from django.db.models.fields import UUIDField
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator
# Create your models here.
class PurchaseOrder(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    order_number=models.CharField(max_length=20,unique=True)
    supplier=models.ForeignKey(Supplier,on_delete=models.CASCADE)
    order_date=models.DateField(auto_now_add=True)
    expected_delivery_date=models.DateField()
    status=models.CharField(max_length=20)
    total_amount=models.DecimalField(max_digits=10,decimal_places=2)
    class meta:
        db_table='purchase_orders'
    def __str__(self):
        return self.name
    
class PurchaseOrderItem(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    purchase_order=models.ForeignKey(PurchaseOrder,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()
    unit_price=models.DecimalField(max_digits=10,decimal_places=2)
    subtotal=models.DecimalField(max_digits=10,decimal_places=2)
    class Meta:
        db_table='purchase_order_items'
    def __str__(self):
        return self.name
  