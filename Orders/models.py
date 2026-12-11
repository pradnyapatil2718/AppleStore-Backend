from django.db import models

from Customer.models import Customer


class Orders(models.Model):
    OrderId = models.AutoField(primary_key=True)
    CustomerId=models.ForeignKey('Customer.Customer',on_delete=models.CASCADE)
    OrderDate=models.DateField()
    TotalAmount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return str(self.CustomerId)
# Create your models here.
