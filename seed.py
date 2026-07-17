import os
import sys
import django

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Category, Brand, Product

admin = User.objects.create_superuser('admin', 'admin@techzone.com', 'admin123')
admin.first_name = 'Admin'
admin.last_name = 'User'
admin.save()

user = User.objects.create_user('customer', 'customer@test.com', 'test1234')
user.first_name = 'John'
user.last_name = 'Doe'
user.save()

cats = {
    'Laptops': Category.objects.create(name='Laptops', slug='laptops', description='Powerful laptops for work and play.'),
    'Smartphones': Category.objects.create(name='Smartphones', slug='smartphones', description='Latest smartphones with cutting-edge technology.'),
    'Audio': Category.objects.create(name='Audio', slug='audio', description='Premium headphones, speakers, and earbuds.'),
    'Cameras': Category.objects.create(name='Cameras', slug='cameras', description='Professional and consumer cameras.'),
    'Wearables': Category.objects.create(name='Wearables', slug='wearables', description='Smartwatches and fitness trackers.'),
    'Accessories': Category.objects.create(name='Accessories', slug='accessories', description='Cables, cases, chargers, and more.'),
}

brands = {
    'Apple': Brand.objects.create(name='Apple', slug='apple'),
    'Samsung': Brand.objects.create(name='Samsung', slug='samsung'),
    'Sony': Brand.objects.create(name='Sony', slug='sony'),
    'Bose': Brand.objects.create(name='Bose', slug='bose'),
    'Canon': Brand.objects.create(name='Canon', slug='canon'),
    'Dell': Brand.objects.create(name='Dell', slug='dell'),
}

products = [
    Product(name='MacBook Pro 16" M3 Max', category=cats['Laptops'], brand=brands['Apple'], price=2499.99, compare_price=2799.99, stock=15, is_featured=True, rating=4.8, num_reviews=234, description='The most powerful MacBook Pro ever with M3 Max chip, 36GB unified memory, and stunning Liquid Retina XDR display.', specs={'Display': '16.2" Liquid Retina XDR', 'Chip': 'Apple M3 Max', 'Memory': '36GB Unified', 'Storage': '1TB SSD', 'Battery': 'Up to 22 hours'}),
    Product(name='Dell XPS 15', category=cats['Laptops'], brand=brands['Dell'], price=1799.99, compare_price=1999.99, stock=20, is_featured=True, rating=4.6, num_reviews=189, description='Stunning OLED display, Intel Core i9 processor, and premium build quality in a thin and light design.', specs={'Display': '15.6" 3.5K OLED', 'Processor': 'Intel Core i9-13900H', 'Memory': '32GB DDR5', 'Storage': '1TB NVMe SSD', 'Graphics': 'NVIDIA RTX 4070'}),
    Product(name='Samsung Galaxy S24 Ultra', category=cats['Smartphones'], brand=brands['Samsung'], price=1299.99, compare_price=1419.99, stock=30, is_featured=True, rating=4.7, num_reviews=567, description='AI-powered Galaxy S24 Ultra with titanium frame, 200MP camera, and built-in S Pen.', specs={'Display': '6.8" Dynamic AMOLED 2X', 'Processor': 'Snapdragon 8 Gen 3', 'Camera': '200MP + 50MP + 12MP + 10MP', 'Battery': '5000mAh', 'Storage': '256GB'}),
    Product(name='iPhone 15 Pro Max', category=cats['Smartphones'], brand=brands['Apple'], price=1199.99, stock=25, is_featured=True, rating=4.9, num_reviews=892, description='Titanium design with A17 Pro chip, 48MP camera system, and Action button.', specs={'Display': '6.7" Super Retina XDR', 'Chip': 'A17 Pro', 'Camera': '48MP Main + 12MP Ultra Wide + 12MP Telephoto', 'Battery': 'Up to 29 hours', 'Storage': '256GB'}),
    Product(name='Sony WH-1000XM5', category=cats['Audio'], brand=brands['Sony'], price=349.99, compare_price=399.99, stock=40, is_featured=True, rating=4.8, num_reviews=1203, description='Industry-leading noise cancelling with Auto NC Optimizer, crystal clear hands-free calling, and up to 30 hours battery.', specs={'Type': 'Over-Ear Wireless', 'ANC': 'Yes - Industry Leading', 'Battery': '30 hours', 'Driver': '30mm', 'Codec': 'LDAC, AAC, SBC'}),
    Product(name='Bose QuietComfort Ultra', category=cats['Audio'], brand=brands['Bose'], price=429.99, stock=25, rating=4.7, num_reviews=678, description='World-class noise cancellation with Immersive Audio for a spatial listening experience.', specs={'Type': 'Over-Ear Wireless', 'ANC': 'Yes - CustomTune', 'Battery': '24 hours', 'Spatial Audio': 'Yes', 'Bluetooth': '5.3'}),
    Product(name='Canon EOS R5 Mark II', category=cats['Cameras'], brand=brands['Canon'], price=4299.99, compare_price=4499.99, stock=8, is_featured=True, rating=4.9, num_reviews=156, description='Full-frame mirrorless camera with 45MP sensor, 8K RAW video, and AI-powered subject detection autofocus.', specs={'Sensor': '45MP Full-Frame CMOS', 'Video': '8K RAW / 4K 120fps', 'AF Points': '1053', 'ISO': '100-51200', 'Stabilization': '8-stop IBIS'}),
    Product(name='Apple Watch Series 9', category=cats['Wearables'], brand=brands['Apple'], price=399.99, stock=35, rating=4.6, num_reviews=432, description='Double tap gesture, brighter display, and carbon neutral options with S9 SiP.', specs={'Display': '45mm Always-On Retina', 'Chip': 'S9 SiP', 'Health': 'Heart Rate, SpO2, Temperature', 'Water Resistance': '50m', 'Battery': '18 hours'}),
    Product(name='Samsung Galaxy Watch 6', category=cats['Wearables'], brand=brands['Samsung'], price=329.99, compare_price=349.99, stock=28, rating=4.5, num_reviews=321, description='Advanced sleep coaching, BioActive sensor, and sapphire crystal glass.', specs={'Display': '44mm Super AMOLED', 'Processor': 'Exynos W930', 'Health': 'Heart Rate, BIA, SpO2', 'Water Resistance': '50m + IP68', 'Battery': '40 hours'}),
    Product(name='Sony Alpha a7 IV', category=cats['Cameras'], brand=brands['Sony'], price=2499.99, stock=12, rating=4.8, num_reviews=289, description='Full-frame hybrid camera with 33MP resolution, advanced AF, and 4K 60p video.', specs={'Sensor': '33MP Full-Frame CMOS', 'Video': '4K 60p / 10-bit', 'AF Points': '759 Phase-Detect', 'ISO': '100-51200', 'Stabilization': '5.5-stop IBIS'}),
    Product(name='AirPods Pro 2', category=cats['Audio'], brand=brands['Apple'], price=249.99, compare_price=279.99, stock=50, is_featured=True, rating=4.8, num_reviews=2100, description='Adaptive Audio, personalized Spatial Audio, and USB-C charging with up to 6 hours of listening time.', specs={'Type': 'True Wireless In-Ear', 'ANC': 'Yes - Adaptive Audio', 'Battery': '6h (30h with case)', 'Chip': 'H2', 'Connectivity': 'Bluetooth 5.3'}),
    Product(name='Dell UltraSharp 27" 4K Monitor', category=cats['Accessories'], brand=brands['Dell'], price=619.99, compare_price=749.99, stock=18, rating=4.7, num_reviews=167, description='27-inch 4K IPS Black panel with 100% sRGB, USB-C hub, and VESA DisplayHDR 400.', specs={'Panel': '27" 4K IPS Black', 'Resolution': '3840 x 2160', 'Color': '100% sRGB, 98% DCI-P3', 'Ports': 'USB-C 90W, HDMI, DP', 'HDR': 'DisplayHDR 400'}),
]

for p in products:
    p.save()

print(f'Created: {User.objects.count()} users, {Category.objects.count()} categories, {Brand.objects.count()} brands, {Product.objects.count()} products')
