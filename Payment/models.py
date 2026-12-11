from django.db import models

class Payment(models.Model):
    PaymentId = models.AutoField(primary_key=True)
    OrderId = models.ForeignKey('Orders.Orders',on_delete=models.CASCADE)
    PaymentDate = models.DateField()
    PaymentMode = models.CharField(max_length=50)
    Amount = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return str(self.PaymentId)

# Create your models here.
