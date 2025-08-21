from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from core.models import Category, Product


class OrderTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='buyer', password='pass1234')
        self.cat = Category.objects.create(name='T', slug='t')
        self.p = Product.objects.create(
            category=self.cat,
            title='P',
            slug='p',
            price=50,
            stock=10
        )

    def test_create_order(self):
        self.client.login(username='buyer', password='pass1234')
        url = '/api/v1/orders/'
        payload = {"items": [{"product_id": self.p.id, "quantity": 2}]}
        res = self.client.post(url, payload, format='json')
        self.assertEqual(res.status_code, 201)
        self.assertEqual(float(res.data['total']), 100.0)
