from django.shortcuts import render
from rest_framework import viewsets

from .models import Inventory, Product, Warehouse, DistribtionCenter
from .serializers import DistributionCenterSerializer, InventorySerializer, ProductSerializer, WarehouseSerializer
# Create your views here.
class ProductViewSet(viewsets.ModelViewSet):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer
class WarehouseViewSet(viewsets.ModelViewSet):
    queryset=Warehouse.objects.all()
    serializer_class=WarehouseSerializer
class InventoryViewSet(viewsets.ModelViewSet):
    queryset=Inventory.objects.all()
    serializer_class=InventorySerializer
class DistributionCenterViewSet(viewsets.ModelViewSet):
    queryset=DistribtionCenter.objects.all()
    serializer_class=DistributionCenterSerializer