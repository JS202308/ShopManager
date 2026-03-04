from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import CheckOut
from Orders.models import Order
from Cart.models import Cart
from Profile.models import Address, Customuser

# checkout/views.py
@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user, active=True)

    if not cart.cartitem_set.exists():
        messages.warning(request, "Ваш кошик порожній. Додайте товари.")
        return redirect('cart:cart_detail')
    
    addresses = Address.objects.filter(user=request.user)

    if request.method == 'POST':
        address_id = request.POST.get('address')
        if address_id:
            address = get_object_or_404(Address, id=address_id, user=request.user)

            checkout = CheckOut.objects.create(
                user=request.user,
                address=address,
                cart=cart,
                payment=False
            )

            
            Order.objects.create(
                user=request.user,          
                checkout=checkout,
                status="Нове"               
            )

            cart.active = False
            cart.save()
            
            messages.success(request, "Замовлення створено! Очікуйте підтвердження.")
            return redirect('checkout:checkout_success', checkout_id=checkout.id)
        else:
            messages.error(request, "Оберіть адресу доставки")

    context = {
        'cart': cart,
        'addresses': addresses,
    }
    return render(request, 'checkout.html', context)


@login_required
def checkout_success(request, checkout_id):
    checkout = get_object_or_404(CheckOut, id=checkout_id, user=request.user)
    order = Order.objects.filter(checkout=checkout).first()
    
    context = {
        'checkout': checkout,
        'order': order,              
        'cart': checkout.cart,
    }
    return render(request, 'checkout_success.html', context)