from django.db import models
from product_app.models import Product, Warehouse, DistribtionCenter
from django.db.models.fields import UUIDField
# Create your models here.
      
class Shipment(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    shipment_number=models.CharField(max_length=20, unique=True)
    warehouse=models.ForeignKey(Warehouse,on_delete=models.CASCADE)
    distribution_center=models.ForeignKey(DistribtionCenter,on_delete=models.CASCADE)
    shipment_date=models.DateField(auto_now_add=True)
    expected_arrival_date=models.DateField()
    status=models.CharField(max_length=20)
    class Meta:
        db_table='shipments'
    def __str__(self):
        return self.name        
    
class ShipmentItem(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    shipment=models.ForeignKey(Shipment,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()
    class Meta:
        db_table='shipment_items'
    def __str__(self):
        return self.name