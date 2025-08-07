from django import forms
from .models import Product,Order,Customer,Category, Supplier, Cart, CartItem, Payment, Review,Inventory,Purchase,Sale,UserAddress

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'image']

class InventoryForm(forms.ModelForm):
    class Meta:
        model = Inventory
        fields = ['product', 'stock', 'reorder_level']  # Correct fields
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'reorder_level': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }
class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['product', 'quantity']

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['product', 'quantity']

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'address', 'phone', 'payment_method', 'payment_data', 'item', 'fullfilled']

#new forms are created :

    
class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'contact_email', 'phone_number', 'address']

class CartForm(forms.ModelForm):
    class Meta:
        model = Cart
        fields = ['buyer']

class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ['cart', 'product', 'quantity']

class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ['cart', 'product', 'quantity']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['order', 'payment_method', 'amount', 'status']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['buyer', 'product', 'rating', 'comment']



class AddressForm(forms.ModelForm):
    class Meta:
        model = UserAddress
        fields = ['address_line1', 'address_line2', 'city', 'state', 'postal_code', 'country']




