from django.core.management.base import BaseCommand
from core.models import Category, Product
from django.utils.text import slugify
from random import randint, uniform


class Command(BaseCommand):
    help = 'Seed initial categories and products'

    def handle(self, *args, **options):
        if Category.objects.exists():
            self.stdout.write(self.style.WARNING('Data already exists. Skipping.'))
            return

        cats = ['Boys', 'Girls', 'Bottles', 'Strollers', 'Soaps']
        cat_objs = []

        for c in cats:
            obj = Category.objects.create(
                name=c,
                slug=slugify(c),
                description=f'{c} category'
            )
            cat_objs.append(obj)

        for i in range(1, 31):
            cat = cat_objs[i % len(cat_objs)]
            price = round(uniform(100, 2000), 2)

            Product.objects.create(
                category=cat,
                title=f"Sample Product {i}",
                slug=f"sample-product-{i}",
                description="A demo product.",
                price=price,
                stock=randint(0, 100),
                is_active=True
            )

        self.stdout.write(self.style.SUCCESS('Seeded categories and products.'))


