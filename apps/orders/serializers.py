from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    product_title = serializers.CharField(source='product.title', read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_title', 'quantity', 'price', 'subtotal']
        read_only_fields = ['price']
        
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    buyer_email = serializers.EmailField(source='buyer.email', read_only=True)
    
    class Meta: 
        model = Order
        fields = ['id', 'buyer', 'buyer_email', 'status', 'total_price', 'shipping_address', 'item', 'created_at', 'updated_at']
        read_only_fields = ['id', 'buyer', 'total_price', 'created_at', 'updated_at']
        
class PlaceOrderSerializer(serializers.Serializer):
    shipping_address =serializers.CharField()
    items = serializers.ListField(
        child=serializers.DictField()
    )
    
    def validate_items(self, items):
        from apps.products.models import Product
        for item in items:
            product_id = item.get('product_id')
            quantity = item.get('quantity', 1)
            if not product_id:
                raise serializers.ValidationError("product_id is required.")
            try:
                product = Product.objects.get(id=product_id, is_available=True)
            except Product.DoesNotExist:
                raise serializers.ValidationError(f"Product {product_id} not found.")
            if product.stock < quantity:
                raise serializers.ValidationError(f"Insufficient stock for {product.title}.")
        return items
