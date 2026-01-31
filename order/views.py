from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from .models import Order, OrderItem
from .serializers import OrderSerializer, CreateOrderSerializer
from product.models import Product


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items__product')

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Criar o pedido
        order = Order.objects.create(user=request.user)

        # Adicionar itens
        items_data = serializer.validated_data['items']
        for item_data in items_data:
            try:
                product = Product.objects.get(
                    id=item_data['product_id'],
                    active=True
                )
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item_data['quantity'],
                    price=product.price
                )
            except Product.DoesNotExist:
                return Response(
                    {'error': f'Produto {item_data["product_id"]} não encontrado ou inativo.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        order.calculate_total()
        order_serializer = OrderSerializer(order)
        return Response(order_serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        order = self.get_object()
        if order.status in ['delivered', 'cancelled']:
            return Response(
                {'error': 'Não é possível cancelar este pedido.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = 'cancelled'
        order.save()
        return Response({'status': 'Pedido cancelado com sucesso.'})
