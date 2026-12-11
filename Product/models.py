from django.db import models
class Product(models.Model):
    ProductId=models.AutoField(primary_key=True)
    ProductName = models.CharField(max_length=200)
    CategoryId = models.ForeignKey('Category.Category', on_delete=models.CASCADE)
    Price       = models.IntegerField()
    Quantity = models.IntegerField()
    Color = models.CharField(max_length=200)
    Storage = models.CharField(max_length=200)
    Description = models.TextField(max_length=300)
    ProductImage = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.ProductName
# Create your models here.
