from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('login/admin/', views.login_admin_view, name='login_admin'),
    path('login/driver/', views.login_driver_view, name='login_driver'),
    path('login/customer/', views.login_customer_view, name='login_customer'),

    path('dashboard/yandex/', views.yandex_dashboard, name='yandex_dashboard'),
    path('dashboard/driver/', views.driver_dashboard, name='driver_dashboard'),
    path('profile/customer/', views.customer_profile, name='customer_profile'),

# Admin CRUD
    path('admins/', views.admin_list, name='admin_list'),
    path('admins/create/', views.admin_create, name='admin_create'),
    path('admins/update/<int:admin_id>/', views.admin_update, name='admin_update'),
    path('admins/delete/<int:admin_id>/', views.admin_delete, name='admin_delete'),


    path('order/accept/<int:order_id>/', views.accept_order, name='accept_order'),
    path('order/arrived/<int:order_id>/', views.driver_arrived, name='driver_arrived'),
    path('order/pay/<int:order_id>/', views.pay_order, name='pay_order'),
    path('order/finish/<int:order_id>/', views.finish_order, name='finish_order'),

    path('drivers/', views.driver_list, name='driver_list'),
    path('customers/', views.customer_list, name='customer_list'),


]