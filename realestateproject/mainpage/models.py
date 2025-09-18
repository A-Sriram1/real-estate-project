from django.db import models

class PaymentDetail(models.Model):
    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi',  'UPI'),
        ('net',  'Net Banking'),
    ]

    name          = models.CharField(max_length=100)
    amount        = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=4, choices=PAYMENT_CHOICES)  # NEW
    card_number   = models.CharField(max_length=16, blank=True)
    expiry_date   = models.CharField(max_length=5,  blank=True)  # MM/YY
    cvv           = models.CharField(max_length=4, blank=True)

    def __str__(self):
        return f"{self.name} – ₹{self.amount} ({self.payment_method})"


class sellingdetails(models.Model):
    name          = models.CharField(max_length=100)
    address       = models.TextField()
    phone = models.CharField(max_length=15)  # NEW
    email   = models.EmailField(max_length=254)
    whatsappno = models.CharField(max_length=15)
    land_location = models.TextField()
    property_address = models.TextField()

    def __str__(self):
          return f"{self.name} - {self.phone} - ({self.property_address})"
# Create your models here.
