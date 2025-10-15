from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Reservation(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='reservations')
    room_number = models.CharField(max_length=10)
    check_in = models.DateField()
    check_out = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Reserva {self.id} - {self.customer}"
