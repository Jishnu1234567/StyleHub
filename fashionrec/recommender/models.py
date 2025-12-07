from django.db import models
from django.contrib.auth.models import User


from django.contrib.auth.models import User


# Define allowed body types
BODY_TYPE_CHOICES = [
    ('rectangle', 'Rectangle'),
    ('hourglass', 'Hourglass'),
    ('pear', 'Pear'),
    ('apple', 'Apple'),
    ('inverted_triangle', 'Inverted Triangle'),
    ('oval', 'Oval'),
    # Add more if needed
]

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    body_image = models.ImageField(upload_to='body_images/', null=True, blank=True)
    body_type = models.CharField(max_length=100, choices=BODY_TYPE_CHOICES, blank=True, null=True)

    def __str__(self):
        return self.user.username

class ClothingItem(models.Model):
    CATEGORY_CHOICES = [
        ('casual', 'Casual'),
        ('formal', 'Formal'),
        ('party', 'Party'),
        ('sport', 'Sport'),
    ]

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    gender = models.CharField(max_length=10)
    image = models.ImageField(upload_to='clothes/')
    description = models.TextField()
    features = models.JSONField()  # for ML (e.g., {"color": "red", "fit": "slim"})

    def __str__(self):
        return self.title

class FashionProduct(models.Model):
    product_id = models.CharField(max_length=100, unique=True)
    gender = models.CharField(max_length=20)
    master_category = models.CharField(max_length=50)
    sub_category = models.CharField(max_length=50)
    base_colour = models.CharField(max_length=30)
    season = models.CharField(max_length=30)
    usage = models.CharField(max_length=30)
    display_name = models.CharField(max_length=255)
    image_name = models.CharField(max_length=255)

    def __str__(self):
        return self.display_name
    
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(FashionProduct, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.title} x {self.quantity}"