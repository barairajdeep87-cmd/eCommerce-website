import os
import django

# Setup django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Category, Product

def populate():
    # 1. Create Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'adminpass')
        print("Superuser created: username 'admin', password 'adminpass'")
    else:
        print("Superuser admin already exists")

    # 2. Create Categories
    electronics, _ = Category.objects.get_or_create(
        name='Electronics',
        slug='electronics',
        description='Gadgets and high-tech devices.'
    )
    accessories, _ = Category.objects.get_or_create(
        name='Accessories',
        slug='accessories',
        description='Sleek accessories and peripherals.'
    )

    # 3. Create Products
    p1, _ = Product.objects.get_or_create(
        category=electronics,
        name='Acoustix Max Headphones',
        slug='acoustix-max-headphones',
        defaults={
            'description': 'Immersive active noise-canceling wireless studio headphones with 40h battery life and dynamic bass.',
            'price': 199.99,
            'image': 'products/headphones.png',
            'stock': 15,
            'available': True
        }
    )
    # Ensure image path is updated
    p1.image = 'products/headphones.png'
    p1.save()

    p2, _ = Product.objects.get_or_create(
        category=electronics,
        name='Apex Smart Watch',
        slug='apex-smart-watch',
        defaults={
            'description': 'Premium smartwatch featuring real-time health metrics, active sport tracking, GPS, and custom watch faces.',
            'price': 149.99,
            'image': 'products/smartwatch.png',
            'stock': 25,
            'available': True
        }
    )
    p2.image = 'products/smartwatch.png'
    p2.save()

    p3, _ = Product.objects.get_or_create(
        category=accessories,
        name='KeyGlide Pro Keyboard',
        slug='keyglide-pro-keyboard',
        defaults={
            'description': 'Sleek mechanical keyboard with RGB backlit keycaps, tactile blue switches, and customizable macros.',
            'price': 129.99,
            'image': 'products/keyboard.png',
            'stock': 10,
            'available': True
        }
    )
    p3.image = 'products/keyboard.png'
    p3.save()

    p4, _ = Product.objects.get_or_create(
        category=electronics,
        name='AeroSound Earbuds',
        slug='aerosound-earbuds',
        defaults={
            'description': 'Ergonomic true wireless earbuds with active noise canceling and deep spatial audio.',
            'price': 79.99,
            'stock': 30,
            'available': True
        }
    )

    p5, _ = Product.objects.get_or_create(
        category=electronics,
        name='PixelView Monitor',
        slug='pixelview-monitor',
        defaults={
            'description': '27-inch 4K HDR ultra-thin monitor with a high refresh rate and premium color accuracy.',
            'price': 349.99,
            'image': 'products/monitor.png',
            'stock': 8,
            'available': True
        }
    )
    p5.image = 'products/monitor.png'
    p5.save()

    p6, _ = Product.objects.get_or_create(
        category=accessories,
        name='GripMaster Mouse',
        slug='gripmaster-mouse',
        defaults={
            'description': 'Ergonomic gaming mouse with ultra-precise optical sensor and custom RGB profiles.',
            'price': 59.99,
            'image': 'products/mouse.png',
            'stock': 15,
            'available': True
        }
    )
    p6.image = 'products/mouse.png'
    p6.save()

    p7, _ = Product.objects.get_or_create(
        category=accessories,
        name='Leather Desk Mat',
        slug='leather-desk-mat',
        defaults={
            'description': 'Premium waterproof vegan leather desk mat for a sleek home office workspace.',
            'price': 39.99,
            'stock': 20,
            'available': True
        }
    )

    print("Seeded Electronics and Accessories categories & products successfully.")

if __name__ == '__main__':
    populate()
