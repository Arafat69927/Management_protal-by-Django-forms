from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
# full_name, phone_number

class ProductUserModel(AbstractUser):
    full_name = models.CharField(max_length=100, null=True)
    phone_number = models.PositiveIntegerField(null=True)
    def __str__(self):
        return f'{self.full_name}'
    
class ProductModel(models.Model):

    CATE_TYPE=[
        ('Vegetable','Vegetable'),
        ('Fishes','Fishes'),
        ('Fruits','Fruits')
    ]

    name=models.CharField(max_length=100, null=True)
    description=models.TextField(max_length=200, null=True)
    image=models.ImageField(upload_to='media/proudct_img', null=True)
    price=models.PositiveIntegerField(null=True)
    qty=models.PositiveIntegerField(null=True)
    total_amount=models.DecimalField(max_digits=10, decimal_places=2, default=0)
    production_date=models.DateField(null=True)
    created_by=models.ForeignKey(ProductUserModel, on_delete=models.CASCADE, max_length=100,related_name='products', null=True)
    category = models.CharField(choices=CATE_TYPE, max_length=100, null=True)
    def __str__(self):
        return f'{self.category}'
    
