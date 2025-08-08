# project1/data_seed.py

from .models import CarType, Admin, Driver, Customer, YandexSystem
from django.contrib.auth.hashers import make_password
import random

def run():
    # 1. CarType qo‘shish
    car_types = ['econom', 'comfort', 'business']
    for ct in car_types:
        CarType.objects.get_or_create(name=ct)

    # CarType ro‘yxati
    all_car_types = list(CarType.objects.all())

    # 2. Adminlar qo‘shish
    for i in range(1, 6):
        Admin.objects.get_or_create(
            username=f'admin{i}',
            defaults={'password': make_password('admin123')}
        )

    # 3. Driverlar qo‘shish
    for i in range(1, 6):
        Driver.objects.get_or_create(
            username=f'driver{i}',
            defaults={
                'password': make_password('driver123'),
                'fullname': f'Driver {i}',
                'car_type': random.choice(all_car_types),
                'place_now': f'Hudud {i}',
                'money': 0,
                'grade': 5.0
            }
        )

    # 4. Customerlar qo‘shish
    for i in range(1, 6):
        Customer.objects.get_or_create(
            username=f'customer{i}',
            defaults={
                'password': make_password('cust123'),
                'fullname': f'Customer {i}',
                'phone_number': f'+99890123456{i}'
            }
        )

    # 5. YandexSystem yaratish
    if not YandexSystem.objects.exists():
        yandex = YandexSystem.objects.create(name="Yandex", cash=0)
        yandex.admins.set(Admin.objects.all())
        yandex.drivers.set(Driver.objects.all())
        yandex.customers.set(Customer.objects.all())
        yandex.save()
        print("✅ YandexSystem yaratildi va bog‘landi.")
    else:
        print("ℹ️ YandexSystem allaqachon mavjud.")

    print("✅ 5 tadan Admin, Driver, Customer, CarType yaratildi.")
