from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.db.models import Prefetch
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderCreateSerializer
from .permissions import IsOwnerOrAdmin


class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [IsOwnerOrAdmin]
    filterset_fields = ['status']
    ordering_fields = ['created_at', 'total']

    def get_queryset(self):
        qs = Order.objects.select_related('user').prefetch_related(
            Prefetch(
                'items',
                queryset=OrderItem.objects.select_related(
                    'product',
                    'product__category'
                )
            )
        )
        if self.request.user.is_staff:
            return qs
        return qs.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action in ['create']:
            return OrderCreateSerializer
        return OrderSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        read_serializer = OrderSerializer(order, context={'request': request})
        return Response(read_serializer.data, status=status.HTTP_201_CREATED)
