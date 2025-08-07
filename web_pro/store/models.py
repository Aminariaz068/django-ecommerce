from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse




class Customer(models.Model):
    user = models.OneToOneField(User,null=False,blank=False,on_delete = models.CASCADE)
    #extra feild will come here
    phone_field = models.CharField(max_length=25)
  
    def __str__(self):
      return str(self.user)
    

    
    
# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    price=models.FloatField()
    description=models.TextField()
    image = models.ImageField(upload_to='store/images/')
   


    def __str__(self):
        return self.name
    


class Inventory(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE)
    stock = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=10)

    def is_out_of_stock(self):
        return self.stock == 0

    def is_low_stock(self):
        return self.stock <= self.reorder_level

    def __str__(self):
        return f"{self.product.name} Inventory"

class Purchase(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    purchase_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Purchased {self.quantity} of {self.product.name}"

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    sale_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sold {self.quantity} of {self.product.name}"




class Order(models.Model):
    name=models.CharField(max_length=200)
    address=models.TextField()
    phone=models.CharField(max_length=100)
    payment_method=models.CharField(max_length=400)
    payment_data=models.TextField(null=True)
    payment_date=models.DateTimeField(auto_now_add=True)
    item=models.TextField(null=True)
    fullfilled=models.BooleanField(default=False)



    def __str__(self):
        return self.name
    
# new tables are added:
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    


# Supplier Model (Represents a supplier who sells products)
class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact_email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()
    
    def __str__(self):
        return self.name

# Shopping Cart Model (Represents a buyer's shopping cart)
class Cart(models.Model):
    buyer = models.ForeignKey(User, related_name='cart', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Cart {self.id} for {self.buyer.username}"

# Cart Item Model (Represents items in a cart)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='cart_items', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    
    def __str__(self):
        return f"Item {self.product.name} in cart {self.cart.id}"

# Payment Model (Represents payment details for orders)

class Payment(models.Model):
    order = models.ForeignKey(Order, related_name='payments', on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50)  
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='pending')
    
    def __str__(self):
        return f"Payment for Order {self.order.id}"

# Review Model (Represents product reviews from buyers)
class Review(models.Model):
    buyer = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    rating = models.PositiveIntegerField()  # Rating from 1 to 5
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Review for {self.product.name} by {self.buyer.username}"

# this is shipping method
class ShippingOption(models.Model):
    name = models.CharField(max_length=100)  # e.g., "Standard Shipping", "Express Shipping"
    cost = models.DecimalField(max_digits=10, decimal_places=2)  # Shipping cost
    estimated_delivery = models.CharField(max_length=100)  # e.g., "3-5 business days"

    def __str__(self):
        return f"{self.name} - ${self.cost} ({self.estimated_delivery})"

class UserAddress(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Link to user
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.address_line1}, {self.city}" 