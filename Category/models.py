from django.db import models
class Category(models.Model):
    CategoryId = models.AutoField(primary_key=True)
    CategoryName = models.CharField(max_length=100)

    def __str__(self):
        return self.CategoryName
# Create your models here.
