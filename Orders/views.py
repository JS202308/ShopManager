from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Order


@login_required
def order_list(request):
    orders = Order.objects.filter(
        user=request.user
    ).select_related(
        'checkout',
        'checkout__address',
        'checkout__cart'
    ).order_by('-create_at')

    if not orders.exists():
        messages.warning(request, "У вас ще немає замовлень.")
        return redirect('cart:cart_detail')

    context = {
        'orders': orders,
    }
    return render(request, 'order_list.html', context)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )
    
    checkout = order.checkout
    if not checkout:
        messages.error(request, "Пов'язаний чекаут не знайдено.")
        return redirect('order_list')

    cart = checkout.cart
    items = cart.cartitem_set.all() if cart else []

    context = {
        'order': order,
        'checkout': checkout,
        'cart': cart,
        'items': items,
        'address': checkout.address,
    }
    return render(request, 'order_detail.html', context)