from rest_framework import serializers
from .models import Inventory, Product, Warehouse ,DistribtionCenter
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = '__all__'
class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = '__all__'
class DistributionCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DistribtionCenter
        fields = '__all__'