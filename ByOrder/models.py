from django.db import models

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('accepted', 'Qabul qilindi'),
    ]
    name = models.CharField(max_length=155)
    address = models.CharField(max_length=155)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
