from rest_framework import serializers
from .models import Order, OrderItem
from core.models import Product
from core.serializers import ProductSerializer


class OrderItemCreateSerializer(serializers.ModelSerializer):
    product_id = serializers.PrimaryKeyRelatedField(
        source='product',
        queryset=Product.objects.filter(is_active=True)
    )

    class Meta:
        model = OrderItem
        fields = ['product_id', 'quantity']


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'total', 'created_at', 'items']
        read_only_fields = ['user', 'total', 'created_at']


class OrderCreateSerializer(serializers.Serializer):
    items = OrderItemCreateSerializer(many=True)

    def validate(self, attrs):
        if not attrs.get('items'):
            raise serializers.ValidationError('Order must contain at least one item.')
        return attrs

    def create(self, validated_data):
        user = self.context['request'].user
        order = Order.objects.create(user=user)
        total = 0
        for item in validated_data['items']:
            product = item['product']
            qty = item.get('quantity', 1)
            price = product.price
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=price
            )
            total += price * qty
        order.total = total
        order.save()
        return order
