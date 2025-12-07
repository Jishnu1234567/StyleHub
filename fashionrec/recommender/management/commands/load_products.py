import csv
import os
from django.core.management.base import BaseCommand
from recommender.models import FashionProduct
from django.conf import settings

class Command(BaseCommand):
    help = 'Load fashion products from styles.csv if image exists'

    def handle(self, *args, **kwargs):
        image_dir = os.path.join(settings.BASE_DIR, 'recommender', 'static', 'dataset', 'images')
        csv_path = os.path.join(settings.BASE_DIR, 'recommender', 'data', 'styles.csv')

        count = 0
        with open(csv_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                product_id = row.get('id', '').strip()
                if not product_id:
                    continue

                image_name = f"{product_id}.jpg"
                image_path = os.path.join(image_dir, image_name)

                if os.path.exists(image_path):
                    FashionProduct.objects.get_or_create(
                        product_id=product_id,
                        gender=row.get('gender', '').strip(),
                        master_category=row.get('masterCategory', '').strip(),
                        sub_category=row.get('subCategory', '').strip(),
                        base_colour=row.get('baseColour', '').strip(),
                        season=row.get('season', '').strip(),
                        usage=row.get('usage', '').strip(),
                        display_name=row.get('productDisplayName', '').strip(),
                        image_name=image_name
                    )
                    count += 1

        self.stdout.write(self.style.SUCCESS(f"✅ Imported {count} products with images."))
