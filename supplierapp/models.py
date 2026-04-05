from django.db import models
from uuid import uuid4
from product_app.models import Product
from django.db.models.fields import UUIDField
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator
# Create your models here.
class Supplier(models.Model):
    id=UUIDField(primary_key=True, default=uuid4, editable=False)
    name=models.CharField(max_length=50)
    code=models.CharField(max_length=20,unique=True)
    contact_email=models.EmailField()
    contact_phone=models.CharField(max_length=20)
    address=models.TextField()
    is_active=models.BooleanField(default=True)
    rating=models.DecimalField(max_digits=2,decimal_places=1,default=0.0,validators=[MinValueValidator(0.0),MaxValueValidator(5.0)])
    products=models.ManyToManyField('product_app.Product',related_name='suppliers')   
    class Meta:
        db_table='supplier'
        ordering=['name']
    def __str__(self):
        return self.name
        
  