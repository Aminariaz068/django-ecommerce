from django.shortcuts import render,redirect,get_object_or_404
from .models import Product,Order,Inventory,ShippingOption, UserAddress
from .forms import ProductForm, OrderForm ,CategoryForm,InventoryForm,PurchaseForm, SaleForm,AddressForm
# Create your views here.



def home(request):
    if 'cart' not in request.session:
        request.session['cart']=[]
    cart = request.session['cart']
    request.session.set_expiry(0)
    ctx={'cart':cart,'cart_size':len(cart)}
    return render(request,'store/home.html',ctx)

def storem(request):
    if 'cart' not in request.session:
        request.session['cart']=[]
    cart = request.session['cart']
    request.session.set_expiry(0)
    store_item =Product.objects.all()
    ctx={'store_item':store_item,'cart_size':len(cart)}
    if request.method == "POST":
        cart.append(int(request.POST['obj_id']))
        return redirect('storem')
    return render(request,'store/store.html',ctx)



def cartitem(cart):
    items=[]
    for item in cart:
        items.append(Product.objects.get(id=item))
    return items

def genItemsList(cart):
    cart_item= cartitem(cart)
    items_list=""
    for item in cart_item:
        items_list += str(item.name)
        items_list += ","
    return items_list



def totalcost(cart):
    cart_item=cartitem(cart)
    price=0
    for item in cart_item:
        price += item.price
    return price

def cartview(request):
    
    cart = request.session['cart']
    request.session.set_expiry(0)
    ctx={'cart':cart,'cart_size':len(cart),'cart_item':cartitem(cart),'total':totalcost(cart)}
    return render(request,'store/cart.html',ctx)

def removefromcart(request):
    request.session.set_expiry(0)
    obj_remove=int(request.POST['obj_id'])
    obj_index=request.session['cart'].index(obj_remove)
    request.session['cart'].pop(obj_index)
    return redirect('cartview')

def checkout(request):
    request.session.set_expiry(0)
    cart = request.session['cart']
    ctx={'cart':cart,'cart_size':len(cart),'total':totalcost(cart)}
    return render(request,'store/checkout.html',ctx)

def completeorder(request):
    request.session.set_expiry(0)
    cart = request.session['cart']
    order=Order()
    order.name=request.POST['name']
    order.address=request.POST['address']
    order.phone=request.POST['phone']
    order.payment_method=request.POST['payment']
    order.payment_data=request.POST['payment_data']
    order.item=genItemsList(cart)
    order.save()
    request.session['cart']=[]
    return render(request,'store/complete.html')

def about(request):
    request.session.set_expiry(0)
    cart = request.session['cart']
    ctx={'cart':cart,'cart_size':len(cart)}
    return render(request,'store/about.html',ctx)




# for adding the record for backend
# View to add a product
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('storem')
    else:
        form = ProductForm()
    return render(request, 'store/add_product.html', {'form': form})

# View to add an order
def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderForm()
    return render(request, 'store/add_order.html', {'form': form})

# View to list all products
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

# View to list all orders
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'store/order_list.html', {'orders': orders})

def product_view(request):
    products = Product.objects.all()
    return render(request, 'store/crud.html', {'products': products})

def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_view')
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/update.html', {'form': form, 'title': 'Edit Product'})

def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_view')
    return render(request, 'store/delete.html', {'product': product})

# views for searching product
def search_products(request):
    query = request.GET.get('q')  
    results = []
    if query:
        # Search only in the Product name
        results = Product.objects.filter(name__icontains=query)
    return render(request, 'store/search_products.html', {'query': query, 'results': results})

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('storem')  # Redirect to the store page after successful category addition
    else:
        form = CategoryForm()
    
    return render(request, 'store/add_category.html', {'form': form})

#for product adding




# Display all inventory items
def inventory_list(request):
    inventories = Inventory.objects.select_related('product')
    return render(request, 'store/inventory_list.html', {'inventories': inventories})

# Add a new inventory item
def add_inventory(request):
    if request.method == 'POST':
        form = InventoryForm(request.POST, request.FILES)  # Ensure to handle image uploads
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = InventoryForm()
    return render(request, 'store/add_inventory.html', {'form': form})

# Update an existing inventory item
def update_inventory(request, inventory_id):
    inventory = get_object_or_404(Inventory, id=inventory_id)
    if request.method == 'POST':
        form = InventoryForm(request.POST, request.FILES, instance=inventory)
        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = InventoryForm(instance=inventory)
    return render(request, 'store/update_inventory.html', {'form': form})

# Handle purchases
def add_purchase(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            purchase = form.save()
            inventory = get_object_or_404(Inventory, product=purchase.product)
            inventory.stock += purchase.quantity
            inventory.save()
            return redirect('inventory_list')
    else:
        form = PurchaseForm()
    return render(request, 'store/add_purchase.html', {'form': form})

# Handle sales
def add_sale(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save()
            inventory = get_object_or_404(Inventory, product=sale.product)
            if inventory.stock >= sale.quantity:
                inventory.stock -= sale.quantity
                inventory.save()
                return redirect('inventory_list')
            else:
                form.add_error(None, 'Not enough stock available!')
    else:
        form = SaleForm()
    return render(request, 'store/add_sale.html', {'form': form})


# this is shiping code
def shipping_view(request):
    shipping_options = ShippingOption.objects.all()
    selected_shipping = None

    if request.method == "POST":
        selected_shipping_id = request.POST.get("shipping_option")
        selected_shipping = ShippingOption.objects.get(id=selected_shipping_id)
        request.session['shipping_cost'] = float(selected_shipping.cost)
        return redirect('checkout')  # Redirect to checkout

    context = {
        'shipping_options': shipping_options,
        'selected_shipping': selected_shipping,
    }
    return render(request, 'store/shiping.html', context)

def add_address_view(request):
    if request.method == "POST":
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            return redirect('shipping')  # Redirect to shipping options
    else:
        form = AddressForm()

    context = {'form': form}
    return render(request, 'store/add_adress.html', context)

def checkout_view(request):
    cart_total = sum(item.price for item in request.session.get('cart', []))
    shipping_cost = request.session.get('shipping_cost', 0)
    total_cost = cart_total + shipping_cost

    context = {
        'cart_total': cart_total,
        'shipping_cost': shipping_cost,
        'total_cost': total_cost,
    }
    return render(request, 'store/checkout.html', context)

def inventory_management(request):
    return render(request, 'store/inventory_management.html')