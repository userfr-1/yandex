from django.shortcuts import render, redirect,get_object_or_404
from django.utils import timezone
from .models import Admin, Driver, Customer, YandexSystem,Order,CarType
from decimal import Decimal



def index_view(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        if role == 'admin':
            return redirect('login_admin')
        elif role == 'driver':
            return redirect('login_driver')
        elif role == 'customer':
            return redirect('login_customer')
    return render(request, 'index.html')

# Admin login
from django.contrib.auth.hashers import check_password

def login_admin_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            admin = Admin.objects.get(username=username)
            if check_password(password, admin.password):
                return redirect('yandex_dashboard')
            else:
                raise Admin.DoesNotExist
        except Admin.DoesNotExist:
            return render(request, 'login.html', {
                'role': 'admin',
                'error': 'Noto‘g‘ri login yoki parol'
            })

    return render(request, 'login.html', {'role': 'admin'})


# Driver login
def login_driver_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            driver = Driver.objects.get(username=username)
            if check_password(password, driver.password):
                request.session['driver_id'] = driver.id
                return redirect('driver_dashboard')
            else:
                raise Driver.DoesNotExist
        except Driver.DoesNotExist:
            return render(request, 'login.html', {
                'role': 'driver',
                'error': 'Login yoki parol xato'
            })

    return render(request, 'login.html', {'role': 'driver'})


# Customer login
def login_customer_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(username=username)
            if check_password(password, customer.password):
                request.session['customer_id'] = customer.id
                return redirect('customer_profile')
            else:
                raise Customer.DoesNotExist
        except Customer.DoesNotExist:
            return render(request, 'login.html', {
                'role': 'customer',
                'error': 'Login yoki parol xato'
            })

    return render(request, 'login.html', {'role': 'customer'})



def yandex_dashboard(request):
    yandex = YandexSystem.objects.first()  # faqat bitta tizim bo'lsa
    if not yandex:
        yandex = YandexSystem.objects.create()  # bo'lmasa avtomatik yaratiladi

    return render(request, 'yandex.html', {'yandex': yandex})

def driver_dashboard(request):
    driver_id = request.session.get('driver_id')
    if not driver_id:
        return redirect('login_driver')

    driver = Driver.objects.get(id=driver_id)

    # Faqat mos car_type’dagi va hali qabul qilinmagan zakazlar
    available_orders = Order.objects.filter(
        car_type=driver.car_type,
        is_accepted=False,
        is_active=True,
    )

    return render(request, 'driver_dashboard.html', {
        'driver': driver,
        'orders': available_orders
    })


def customer_profile(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login_customer')

    customer = Customer.objects.get(id=customer_id)

    # Zakaz berish formasi orqali POST bo‘lsa
    if request.method == 'POST':
        start = request.POST.get('start_place')
        finish = request.POST.get('finish_place')
        car_type_id = request.POST.get('car_type')

        Order.objects.create(
            customer=customer,
            start_place=start,
            finish_place=finish,
            car_type_id=car_type_id
        )

        return redirect('customer_profile')  # Sahifani qayta yuklash

    # Barcha car type’lar
    car_types = CarType.objects.all()

    # Eng so‘nggi zakazni ko‘rish (status ko‘rsatish uchun)
    active_order = Order.objects.filter(
        customer=customer
    ).order_by('-created_at').first()

    return render(request, 'customer_profile.html', {
        'customer': customer,
        'car_types': car_types,
        'order': active_order
    })


def accept_order(request, order_id):
    driver_id = request.session.get('driver_id')
    if not driver_id:
        return redirect('login_driver')

    try:
        order = Order.objects.get(id=order_id, is_accepted=False)
        driver = Driver.objects.get(id=driver_id)

        order.driver = driver
        order.is_accepted = True
        order.finished_at = timezone.now()
        order.total_price = 15000  # Masalan, statik narx hozircha
        order.save()

        # Pulni Yandex tizimiga tushirish
        yandex = YandexSystem.objects.first()
        yandex.cash += order.total_price
        yandex.save()

        return redirect('driver_dashboard')

    except Order.DoesNotExist:
        return redirect('driver_dashboard')


# ADMIN LIST
def admin_list(request):
    admins = Admin.objects.all()
    return render(request, 'crud/admin_list.html', {'admins': admins})

# ADMIN CREATE
def admin_create(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        Admin.objects.create(username=username, password=password)
        return redirect('admin_list')
    return render(request, 'crud/admin_form.html', {'action': 'create'})

# ADMIN UPDATE
def admin_update(request, admin_id):
    admin = Admin.objects.get(id=admin_id)
    if request.method == 'POST':
        admin.username = request.POST.get('username')
        admin.password = request.POST.get('password')
        admin.save()
        return redirect('admin_list')
    return render(request, 'crud/admin_form.html', {'action': 'update', 'admin': admin})

# ADMIN DELETE
def admin_delete(request, admin_id):
    admin = Admin.objects.get(id=admin_id)
    if request.method == 'POST':
        admin.delete()
        return redirect('admin_list')
    return render(request, 'crud/admin_confirm_delete.html', {'admin': admin})


def driver_arrived(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.is_driver_arrived = True
    order.save()
    return redirect('driver_dashboard')

def pay_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if order.is_driver_arrived:
        order.is_paid = True
        order.save()
    return redirect('customer_profile')


def finish_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if order.is_paid and not order.is_finished:
        order.is_finished = True
        order.finished_at = timezone.now()
        order.save()

        # YandexSystem balansini yangilash
        yandex = YandexSystem.objects.first()
        if yandex:
            yandex.cash += Decimal(order.total_price or 0)
            yandex.save()

    return redirect('driver_dashboard')
