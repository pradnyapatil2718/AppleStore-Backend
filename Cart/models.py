from django.db import models


class Cart(models.Model):
    CartId = models.AutoField(primary_key=True)
    CustomerId = models.ForeignKey('Customer.Customer',on_delete=models.CASCADE)
    ProductId = models.ForeignKey('Product.Product',on_delete=models.CASCADE)
    Quantity = models.IntegerField()
