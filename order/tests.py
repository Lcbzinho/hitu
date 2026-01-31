from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Order, OrderItem
from product.models import Product, Category


class OrderModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            title='Ficção',
            slug='ficcao'
        )
        self.product = Product.objects.create(
            title='1984',
            description='Livro distópico',
            price=29.90,
            category=self.category
        )
        self.order = Order.objects.create(user=self.user)

    def test_order_creation(self):
        self.assertEqual(self.order.user, self.user)
        self.assertEqual(self.order.status, 'pending')
        self.assertEqual(self.order.total, 0)

    def test_order_item_creation(self):
        item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=2
        )
        self.assertEqual(item.price, 29.90)
        self.assertEqual(item.subtotal, 59.80)

    def test_order_total_calculation(self):
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=2
        )
        self.order.refresh_from_db()
        from decimal import Decimal
        self.assertEqual(self.order.total, Decimal('59.80'))


class OrderAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            title='Ficção',
            slug='ficcao'
        )
        self.product = Product.objects.create(
            title='1984',
            description='Livro distópico',
            price=29.90,
            category=self.category
        )

    def test_create_order_unauthorized(self):
        data = {
            'items': [
                {'product_id': self.product.id, 'quantity': 2}
            ]
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_order_authorized(self):
        self.client.force_authenticate(user=self.user)
        data = {
            'items': [
                {'product_id': self.product.id, 'quantity': 2}
            ]
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['total'], '59.80')

    def test_list_user_orders(self):
        self.client.force_authenticate(user=self.user)
        order = Order.objects.create(user=self.user)
        OrderItem.objects.create(
            order=order,
            product=self.product,
            quantity=1
        )
        
        response = self.client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_cancel_order(self):
        self.client.force_authenticate(user=self.user)
        order = Order.objects.create(user=self.user)
        
        response = self.client.post(f'/api/orders/{order.id}/cancel/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        order.refresh_from_db()
        self.assertEqual(order.status, 'cancelled')
