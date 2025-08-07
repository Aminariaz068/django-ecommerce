"""estore URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from store import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('', views.home,name='home'),
    path('admin/', admin.site.urls),
    path('storem/',views.storem,name='storem'),
    path('cartview/',views.cartview,name='cartview'),
    path('removefromcart/',views.removefromcart,name='removefromcart'),
    path('checkout/',views.checkout,name='checkout'),
    path('completeorder/',views.completeorder,name='completeorder'),
    path('about/',views.about,name='about'),
    path('add-product/', views.add_product, name='add_product'),
    path('add-order/', views.add_order, name='add_order'),
    path('products/', views.product_list, name='product_list'),
    path('orders/', views.order_list, name='order_list'),
    path("account/",include("account.urls")),
    path('update/<int:pk>/', views.update_product, name='update_product'),
    path('delete/<int:pk>/', views.delete_product, name='delete_product'),
    path('crud/', views.product_view, name='product_view'),
    path('search/', views.search_products, name='search_products'),
    path('add-inventory/', views.add_inventory, name='add_inventory'),
    path('inventory-list/', views.inventory_list, name='inventory_list'),
    path('update-inventory/<int:inventory_id>/', views.update_inventory, name='update_inventory'),
    path('add-purchase/', views.add_purchase, name='add_purchase'),
    path('add-sale/', views.add_sale, name='add_sale'),
     path('shipping/', views.shipping_view, name='shipping'),  # Shipping options page
    path('add-address/', views.add_address_view, name='add_address'),  # Add shipping address page
    path('checkout/', views.checkout_view, name='checkout'),
    path('inventory/', views.inventory_management, name='inventory_management'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
