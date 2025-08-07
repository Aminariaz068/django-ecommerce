from django.contrib import admin

from .models import Product,Order,Customer,Category, Supplier, Cart, CartItem, Payment, Review,Inventory,Purchase,Sale,UserAddress,ShippingOption

# Register your models here.

admin.site.register(Product)
admin.site.register(Inventory) 
admin.site.register(Purchase)  
admin.site.register(Sale)           
admin.site.register(Order)
admin.site.register(Customer) 
admin.site.register(Category)
admin.site.register(Supplier)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Payment)
admin.site.register(Review)  
admin.site.register(UserAddress)
admin.site.register(ShippingOption)  
          
