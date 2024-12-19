from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.index_s,name='index'),
    path('index',views.index_s,name='index'),
    path('view_product/<int:id>',views.view_product_s,name='view_product'),
    path('shop',views.shop_s,name='shop'),
    path('account',views.myaccount,name='account'),
    path('add_to_cart',views.add_to_cart,name='add_to_cart'),
	path('checkout',views.checkout,name='checkout'),
	path('cart_remove/<int:id>',views.cart_remove,name='cart_remove'),
    path('customer_home',views.customer_home,name='customer_home'),
	path('customer_order',views.customer_order,name='customer_order'),
	path('customer_order_details/<int:ono>',views.customer_order_details,name='customer_order_details'),
	path('change_password',views.change_password,name='change_password'),
	path('change_address',views.change_address,name='change_address'),
]

if settings.DEBUG:
    urlpatterns.extend(static(settings.STATIC_URL, document_root=settings.STATIC_ROOT))
    urlpatterns.extend(static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT))