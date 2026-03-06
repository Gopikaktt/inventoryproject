
from rest_framework import serializers
from .models import Product, Category

class ProductSerializer(serializers.ModelSerializer):

    is_low_stock = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'category', 'quantity', 'price', 'is_low_stock']

    def get_is_low_stock(self, obj):
        return obj.quantity <= obj.low_stock_threshold



class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'product_count']

    def get_product_count(self, obj):
        # Count all products related to this category
        return Product.objects.filter(category=obj).count()
