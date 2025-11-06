from django.test import TestCase
from rest_framework.test import APIClient
from .models import Product, Category


class ProductsFeatureTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_categories_list_is_public(self):
        resp = self.client.get("/api/categories/")
        self.assertEqual(resp.status_code, 200)

    def test_filter_products_by_category_slug_and_in_stock(self):
        cat = Category.objects.create(name="Papeterie", slug="papeterie")
        p_ok = Product.objects.create(name="Crayon", price="2.00", stock=10, category=cat)
        p_zero = Product.objects.create(name="Cahier", price="3.00", stock=0, category=cat)
        other = Product.objects.create(name="Souris", price="5.00", stock=5)

        resp = self.client.get(
            "/api/products/?category=papeterie&in_stock=true&min_price=1&max_price=4&ordering=price"
        )
        self.assertEqual(resp.status_code, 200)
        names = [item["name"] for item in resp.json().get("results", [])]
        self.assertIn(p_ok.name, names)
        self.assertNotIn(p_zero.name, names)
        self.assertNotIn(other.name, names)
