from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from core.models import Category, Product


class ProductTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u', password='pass1234')
        self.staff = User.objects.create_user(username='admin', password='pass1234', is_staff=True)
        self.cat = Category.objects.create(name='Test', slug='test')
        self.prod = Product.objects.create(category=self.cat, title='P1', slug='p1', price=100, stock=5)

    def test_list_products(self):
        url = '/api/v1/products/'
        res = self.client.get(url)
        self.assertEqual(res.status_code, 200)
        self.assertGreaterEqual(res.data['count'], 1)

    def test_create_product_requires_staff(self):
        url = '/api/v1/products/'
        payload = {
            "title": "X",
            "slug": "x",
            "price": "10.00",
            "stock": 5,
            "category_id": self.cat.id
        }
        # non-auth
        res = self.client.post(url, payload, format='json')
        self.assertEqual(res.status_code, 403)

        # staff
        self.client.force_authenticate(self.staff)
        res = self.client.post(url, payload, format='json')
        self.assertEqual(res.status_code, 201)
