from django.db import models

class OrderDetail(models.Model):
    OrderDetailId = models.AutoField(primary_key=True)
    OrderId = models.ForeignKey('Orders.Orders',on_delete=models.CASCADE)
    ProductId = models.ForeignKey('Product.Product',on_delete=models.CASCADE)
    Quantity = models.IntegerField()
    Price = models.IntegerField()
    Amount = models.IntegerField()

    def __str__(self):
        return str(self.OrderId)
# Create your models here.
