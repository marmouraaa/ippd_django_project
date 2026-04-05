from django.shortcuts import render
from rest_framework import viewsets

from .models import PurchaseOrder, PurchaseOrderItem
from .serializers import PurchaseOrderItemSerializer, PurchaseOrderSerializer
# Create your views here.
class ProductViewSet(viewsets.ModelViewSet):
    queryset=PurchaseOrder.objects.all()
    serializer_class=PurchaseOrderSerializer
    
class PurchaseOrderItemViewSet(viewsets.ModelViewSet):
    queryset=PurchaseOrderItem.objects.all()
    serializer_class=PurchaseOrderItemSerializer