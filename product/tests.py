from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Product, Category


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            title='Ficção',
            slug='ficcao',
            description='Livros de ficção'
        )

    def test_category_creation(self):
        self.assertEqual(self.category.title, 'Ficção')
        self.assertTrue(self.category.active)
        self.assertEqual(str(self.category), 'Ficção')


class ProductModelTest(TestCase):
    def setUp(self):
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

    def test_product_creation(self):
        self.assertEqual(self.product.title, '1984')
        self.assertEqual(self.product.price, 29.90)
        self.assertTrue(self.product.active)
        self.assertEqual(self.product.category, self.category)


class ProductAPITest(APITestCase):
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

    def test_get_products_list(self):
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_product_detail(self):
        response = self.client.get(f'/api/products/{self.product.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], '1984')

    def test_create_product_unauthorized(self):
        data = {
            'title': 'Novo Livro',
            'description': 'Descrição',
            'price': 39.90,
            'category_id': self.category.id
        }
        response = self.client.post('/api/products/', data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_product_authorized(self):
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Novo Livro',
            'description': 'Descrição',
            'price': 39.90,
            'category_id': self.category.id
        }
        response = self.client.post('/api/products/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
