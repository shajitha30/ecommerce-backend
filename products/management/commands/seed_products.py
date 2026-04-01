"""
Management command to seed the database with example categories and products.
Usage: python manage.py seed_products
"""

from django.core.management.base import BaseCommand
from django.utils.text import slugify
from products.models import Category, Product


SEED_DATA = [
    {
        "category": "Electronics",
        "products": [
            {
                "name": "Wireless Noise-Cancelling Headphones",
                "description": "Premium over-ear headphones with 30-hour battery life and active noise cancellation.",
                "price": "149.99",
                "stock": 50,
                "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400",
            },
            {
                "name": "Mechanical Keyboard",
                "description": "TKL mechanical keyboard with Cherry MX Red switches and RGB backlight.",
                "price": "89.99",
                "stock": 30,
                "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400",
            },
            {
                "name": "4K Webcam",
                "description": "Ultra HD webcam with built-in microphone and auto-focus for crystal-clear video calls.",
                "price": "119.99",
                "stock": 20,
                "image_url": "https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=400",
            },
        ],
    },
    {
        "category": "Clothing",
        "products": [
            {
                "name": "Classic Oxford Shirt",
                "description": "Slim-fit cotton oxford shirt available in multiple colours. Machine washable.",
                "price": "39.99",
                "stock": 100,
                "image_url": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=400",
            },
            {
                "name": "Slim-Fit Chino Trousers",
                "description": "Versatile chinos in stretch cotton blend. Perfect for smart-casual occasions.",
                "price": "49.99",
                "stock": 80,
                "image_url": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=400",
            },
        ],
    },
    {
        "category": "Home & Kitchen",
        "products": [
            {
                "name": "Pour-Over Coffee Set",
                "description": "Borosilicate glass dripper with precision-flow lid and 40 paper filters included.",
                "price": "34.99",
                "stock": 60,
                "image_url": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400",
            },
            {
                "name": "Bamboo Cutting Board Set",
                "description": "Set of 3 eco-friendly bamboo boards with juice grooves and non-slip feet.",
                "price": "27.99",
                "stock": 45,
                "image_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400",
            },
            {
                "name": "Stainless Steel Water Bottle",
                "description": "Double-wall insulated 750 ml bottle. Keeps drinks cold 24 h, hot 12 h.",
                "price": "24.99",
                "stock": 120,
                "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400",
            },
        ],
    },
    {
        "category": "Books",
        "products": [
            {
                "name": "Clean Code",
                "description": "A handbook of agile software craftsmanship by Robert C. Martin.",
                "price": "29.99",
                "stock": 35,
                "image_url": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400",
            },
            {
                "name": "The Pragmatic Programmer",
                "description": "Your journey to mastery — 20th anniversary edition by Hunt & Thomas.",
                "price": "34.99",
                "stock": 25,
                "image_url": "https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400",
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Seed the database with example categories and products."

    def add_arguments(self, parser):
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete all existing products and categories before seeding.",
        )

    def handle(self, *args, **options):
        if options["clear"]:
            Product.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.WARNING("Cleared existing products and categories."))

        created_categories = 0
        created_products = 0

        for entry in SEED_DATA:
            cat_name = entry["category"]
            category, cat_created = Category.objects.get_or_create(
                name=cat_name,
                defaults={"slug": slugify(cat_name)},
            )
            if cat_created:
                created_categories += 1

            for p in entry["products"]:
                _, prod_created = Product.objects.get_or_create(
                    name=p["name"],
                    defaults={
                        "description": p["description"],
                        "price": p["price"],
                        "stock": p["stock"],
                        "image_url": p["image_url"],
                        "category": category,
                        "is_active": True,
                    },
                )
                if prod_created:
                    created_products += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeding complete: {created_categories} categories and {created_products} products created."
            )
        )
