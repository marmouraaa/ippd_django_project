from uuid import uuid4

from django.db import models
from django.db.models.fields import UUIDField
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator

class Product(models.Model):
    id=UUIDField(primary_key=True, default=uuid4, editable=True)
    sku=models.CharField(max_length=70,unique=True)
    name=models.CharField(max_length=50)
    description=models.TextField()
    unit_price=models.DecimalField(max_digits=10,decimal_places=2)
    category=models.CharField(max_length=50)
    is_active=models.BooleanField(default=True)
    photo=models.ImageField(upload_to='images/products/',blank=True,null=True,validators=[FileExtensionValidator(allowed_extensions=['jpg','jpeg','png'])])
    manufactured_date=models.DateField(auto_now_add=True)
    expiry_date=models.DateField(auto_now=True)
    

    class Meta:
        #renomer la table
        db_table='products'
        # ordre decrointant par date car feha - o croissnant par nom mefihesh - 
        ordering=['-manufactured_date','name']
        # besh nlawjo 
        indexes=[
            models.Index(fields=['name','category'])
        ]
        #menheboush nbadlouha fel base 
        managed=False
        #constraints=[ models.UniqueConstraint(fields=['sku'],name='unique_sku')
        
    def __str__(self):
        return self.name
   
class Warehouse(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    code=models.CharField(max_length=50, unique=True)
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    capacity_sqft=models.PositiveIntegerField()
    is_active=models.BooleanField(default=True)
    class Meta:
        db_table='warehouses'
    def __str__(self):
        return self.name

class Inventory(models.Model):
    Warehouse = models.ForeignKey(Warehouse,on_delete=models.CASCADE)
    Product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity_on_hand=models.PositiveIntegerField()
    reorder_point=models.PositiveIntegerField()
    max_stock_level=models.PositiveIntegerField()
    last_updated=models.DateTimeField(auto_now=True)
    class Meta:
        db_table='inventory'
    def __str__(self):
        return self.name
        
class DistribtionCenter(models.Model):
    id=models.UUIDField(primary_key=True, editable=False)
    code=models.CharField(max_length=50, unique=True)
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    service_region=models.CharField(max_length=100)
    is_active=models.BooleanField(default=True)
    class Meta:
        db_table='distribution_centers'
    def __str__(self):
        return self.name
  