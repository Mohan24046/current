from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    connection_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.user.username} - {self.connection_number}"

class Bill(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    units_consumed = models.FloatField()
    amount = models.FloatField()
    due_date = models.DateField()
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Bill {self.id} - {self.customer.user.username}"

class Payment(models.Model):
    bill = models.OneToOneField(Bill, on_delete=models.CASCADE)
    payment_date = models.DateField(auto_now_add=True)
    payment_mode = models.CharField(max_length=20, choices=[('Online','Online'),('Offline','Offline')])
    amount_paid = models.FloatField()

    def __str__(self):
        return f"Payment {self.id} - {self.bill.customer.user.username}"
