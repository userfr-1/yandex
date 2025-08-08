from django.contrib.auth.models import AbstractUser
from django.db import models

class CarType(models.Model):
    TYPE_CHOICES = [
        ('business', 'Business'),
        ('comfort', 'Comfort'),
        ('econom', 'Econom'),
    ]
    name = models.CharField(max_length=20, choices=TYPE_CHOICES, unique=True)

    def __str__(self):
        return self.name


class Admin(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)  # Hash bilan saqlanadi

    def __str__(self):
        return self.username



class Driver(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)
    fullname = models.CharField(max_length=100)
    car_type = models.ForeignKey(CarType, on_delete=models.SET_NULL, null=True)
    money = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    grade = models.FloatField(default=5.0)
    place_now = models.CharField(max_length=100)
    distance = models.FloatField(default=0.0)
    review = models.TextField(blank=True)

    def __str__(self):
        return self.fullname



class Customer(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)
    fullname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.fullname



class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True)
    car_type = models.ForeignKey(CarType, on_delete=models.SET_NULL, null=True)
    start_place = models.CharField(max_length=100)
    finish_place = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    is_accepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_driver_arrived = models.BooleanField(default=False)  # 3-bosqich
    is_paid = models.BooleanField(default=False)  # 5-bosqich
    is_finished = models.BooleanField(default=False)  # 6-bosqich

    def __str__(self):
        return f"Order {self.id} by {self.customer.fullname}"



class YandexSystem(models.Model):
    name = models.CharField(max_length=50, default="Yandex")
    cash = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    drivers = models.ManyToManyField(Driver)
    customers = models.ManyToManyField(Customer)
    admins = models.ManyToManyField(Admin)

    def __str__(self):
        return self.name
