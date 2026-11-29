from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = "Add sample products"
    def handle(self, *args, **kwargs):
        if Product.objects.exists():
            self.stdout.write("Products already exist."); return
        data = [
            ("Wireless Headphones", "Comfortable over-ear headphones with 30 hours of battery.", 1999, "🎧"),
            ("Smart Watch", "Track steps, heart rate and notifications.", 2999, "⌚"),
            ("Backpack", "Water-resistant backpack with laptop sleeve.", 1299, "🎒"),
            ("Sneakers", "Lightweight everyday running shoes.", 2499, "👟"),
            ("Coffee Mug", "Ceramic mug, 350 ml, dishwasher safe.", 299, "☕"),
            ("Desk Lamp", "LED lamp with adjustable brightness.", 799, "💡"),
        ]
        for n, d, p, e in data:
            Product.objects.create(name=n, description=d, price=p, emoji=e)
        self.stdout.write("Added 6 sample products.")
