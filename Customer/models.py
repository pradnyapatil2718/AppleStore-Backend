from django.db import models

class Customer(models.Model):
    CustomerId = models.AutoField(primary_key=True)
    CustomerName = models.TextField()
    Email = models.EmailField()
    Mobile = models.CharField(max_length=50)
    Address = models.TextField()
    City = models.TextField()
    Password = models.TextField()

    @property
    def is_authenticated(self):
        return True

    def __str__(self):
        return self.CustomerName
# Create your models here.
