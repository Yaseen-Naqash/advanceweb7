import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal

from base.models import (
    Product, Cart, CartItem, Property, Comment, ProductImage
)


class Command(BaseCommand):
    help = 'Populates the database with dummy data for testing the admin panel'

    def add_arguments(self, parser):
        parser.add_argument(
            '--products', type=int, default=50,
            help='Number of products to create (default: 50)'
        )
        parser.add_argument(
            '--users', type=int, default=10,
            help='Number of users to create (default: 10)'
        )
        parser.add_argument(
            '--flush', action='store_true',
            help='Delete existing data before populating'
        )

    def handle(self, *args, **options):
        n_products = options['products']
        n_users = options['users']

        if options['flush']:
            self.stdout.write('Flushing existing data...')
            Comment.objects.all().delete()
            CartItem.objects.all().delete()
            Cart.objects.all().delete()
            Property.objects.all().delete()
            ProductImage.objects.all().delete()
            Product.objects.all().delete()
            User.objects.filter(is_superuser=False).delete()

        # ---- Users ----
        self.stdout.write('Creating users...')
        users = []
        first_names = ['Ali', 'Sara', 'Reza', 'Maryam', 'Hassan', 'Neda',
                       'Omid', 'Zahra', 'Kaveh', 'Leila']
        last_names = ['Ahmadi', 'Karimi', 'Hosseini', 'Rezaei', 'Moradi',
                      'Sadeghi', 'Jafari', 'Ebrahimi']

        for i in range(n_users):
            first = random.choice(first_names)
            last = random.choice(last_names)
            username = f"{first.lower()}_{last.lower()}_{i}"
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f'{username}@example.com',
                    'first_name': first,
                    'last_name': last,
                }
            )
            if created:
                user.set_password('password123')
                user.save()
            users.append(user)
        self.stdout.write(self.style.SUCCESS(f'  Created {len(users)} users'))

        # ---- Product Images (shared pool) ----
        self.stdout.write('Creating product images...')
        images = []
        for i in range(1, 21):
            img = ProductImage.objects.create(
                image=f'productsImages/dummy_{i}.jpg'  # placeholder path
            )
            images.append(img)
        self.stdout.write(self.style.SUCCESS(f'  Created {len(images)} images'))

        # ---- Products ----
        self.stdout.write('Creating products...')
        titles = [
            'Laptop', 'Smartphone', 'Headphones', 'Keyboard', 'Mouse',
            'Monitor', 'Tablet', 'Smart Watch', 'Speaker', 'Charger',
            'Camera', 'Printer', 'Router', 'Hard Drive', 'USB Hub',
            'Microphone', 'Webcam', 'Stand', 'Cable', 'Power Bank',
            'Backpack', 'Notebook', 'Pen Set', 'Desk Lamp', 'Chair',
        ]
        descriptions = [
            'High quality product with excellent features.',
            'Perfect for everyday use. Durable and reliable.',
            'Latest model with improved performance.',
            'Great value for money. Customer favorite.',
            'Compact design, easy to carry around.',
            'Professional grade. Built to last.',
            'Sleek and modern. Fits any workspace.',
            'Energy efficient and eco-friendly.',
        ]

        products = []
        for i in range(n_products):
            title = f"{random.choice(titles)} {i + 1}"
            price = random.randint(10_000, 5_000_000)  # Toman range
            quantity = random.randint(0, 200)
            product = Product.objects.create(
                title=title,
                description=random.choice(descriptions),
                price=price,
                rating=Decimal(str(round(random.uniform(1.0, 5.0), 1))),
                isStock=quantity > 0,
                quantity=quantity,
                expiration=timezone.now().date() + timedelta(
                    days=random.randint(30, 730)
                ),
                staticDiscount=random.choice([0, 0, 0, 5000, 10000]),
                percentageDiscount=random.choice([0, 0, 5, 10, 15, 20, 25]),
            )
            # Attach 1-3 random images
            product.images.set(random.sample(images, random.randint(1, 3)))
            products.append(product)
        self.stdout.write(self.style.SUCCESS(f'  Created {len(products)} products'))

        # ---- Properties ----
        self.stdout.write('Creating properties...')
        prop_defs = [
            ('Color', ['Red', 'Blue', 'Black', 'White', 'Silver', 'Green']),
            ('Brand', ['Acme', 'TechCorp', 'GadgetCo', 'Prime', 'Nova']),
            ('Material', ['Plastic', 'Metal', 'Glass', 'Wood', 'Fabric']),
            ('Warranty', ['6 months', '1 year', '2 years', '3 years']),
            ('Size', ['Small', 'Medium', 'Large', 'XL']),
        ]
        n_props = 0
        for title, values in prop_defs:
            for value in values:
                prop = Property.objects.create(title=title, value=value)
                prop.products.set(
                    random.sample(products, random.randint(2, min(15, len(products))))
                )
                n_props += 1
        self.stdout.write(self.style.SUCCESS(f'  Created {n_props} properties'))

        # ---- Carts + CartItems ----
        self.stdout.write('Creating carts and cart items...')
        n_carts = 0
        n_items = 0
        for user in users:
            n_user_carts = random.randint(0, 2)
            for _ in range(n_user_carts):
                cart = Cart.objects.create(user=user)
                n_carts += 1
                for _ in range(random.randint(1, 5)):
                    product = random.choice(products)
                    # Create a standalone item first (M2M expects Product objects)
                    item = CartItem.objects.create(
                        product=product,
                        quantity=random.randint(1, 4),
                    )
                    cart.products.add(product)
                    n_items += 1
        self.stdout.write(
            self.style.SUCCESS(f'  Created {n_carts} carts, {n_items} cart items')
        )

        # ---- Comments ----
        self.stdout.write('Creating comments...')
        comment_texts = [
            'Great product, highly recommend!',
            'Works as expected. Good value.',
            'Not bad, but could be better.',
            'Excellent quality and fast shipping.',
            'Exactly what I needed.',
            'Would buy again.',
            'A bit expensive for what it is.',
            'Very satisfied with this purchase.',
            'The product stopped working after a week.',
            'Perfect fit for my needs.',
        ]
        n_comments = 0
        for _ in range(n_products * 3):
            Comment.objects.create(
                user=random.choice(users),
                text=random.choice(comment_texts),
                product=random.choice(products),
            )
            n_comments += 1
        self.stdout.write(self.style.SUCCESS(f'  Created {n_comments} comments'))

        self.stdout.write(self.style.SUCCESS('\nDone! Database populated successfully.'))
        self.stdout.write(
            f'  Users: {len(users)} | Products: {len(products)} | '
            f'Carts: {n_carts} | Comments: {n_comments}'
        )