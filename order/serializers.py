from rest_framework import serializers
from .models import Order, OrderItem
from product.serializers import ProductSerializer
from product.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        source='product',
        write_only=True
    )
    subtotal = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_id', 'quantity', 'price', 'subtotal']
        read_only_fields = ['price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'user',
            'items',
            'total',
            'status',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['total', 'created_at', 'updated_at']


class CreateOrderSerializer(serializers.Serializer):
    items = serializers.ListField(
        child=serializers.DictField(
            child=serializers.IntegerField()
        )
    )

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("O pedido deve ter pelo menos um item.")
        
        for item in value:
            if 'product_id' not in item or 'quantity' not in item:
                raise serializers.ValidationError(
                    "Cada item deve ter 'product_id' e 'quantity'."
                )
            if item['quantity'] < 1:
                raise serializers.ValidationError("A quantidade deve ser maior que zero.")
        
        return value
