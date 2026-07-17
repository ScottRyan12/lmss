from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from cart.models import Cart
from store.models import Product


@login_required
def checkout(request):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart or not cart.items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_detail')

    items = cart.items.select_related('product').all()
    subtotal = cart.total
    shipping = 0 if subtotal >= 100 else 9.99
    tax = round(subtotal * 0.08, 2)
    grand_total = round(subtotal + shipping + tax, 2)

    if request.method == 'POST':
        full_name = request.POST.get('full_name', f'{request.user.first_name} {request.user.last_name}')
        email = request.POST.get('email', request.user.email)
        phone = request.POST.get('phone', '')
        address_line_1 = request.POST.get('address_line_1', '')
        address_line_2 = request.POST.get('address_line_2', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        country = request.POST.get('country', 'United States')
        payment_method = request.POST.get('payment_method', 'credit_card')

        if not all([full_name, email, phone, address_line_1, city, state, zip_code]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'orders/checkout.html', {
                'cart': cart, 'items': items, 'subtotal': subtotal,
                'shipping': shipping, 'tax': tax, 'grand_total': grand_total,
            })

        order = Order.objects.create(
            user=request.user, full_name=full_name, email=email, phone=phone,
            address_line_1=address_line_1, address_line_2=address_line_2,
            city=city, state=state, zip_code=zip_code, country=country,
            payment_method=payment_method, subtotal=subtotal,
            shipping_cost=shipping, tax=tax, total=grand_total,
            payment_status='completed', status='processing',
        )

        for item in items:
            OrderItem.objects.create(
                order=order, product=item.product,
                product_name=item.product.name,
                product_price=item.product.price,
                quantity=item.quantity, subtotal=item.subtotal,
            )
            product = item.product
            product.stock -= item.quantity
            product.sold += item.quantity
            product.save()

        cart.items.all().delete()
        return redirect('orders:order_confirmation', order_number=order.order_number)

    context = {
        'cart': cart, 'items': items, 'subtotal': subtotal,
        'shipping': shipping, 'tax': tax, 'grand_total': grand_total,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def order_confirmation(request, order_number):
    order = Order.objects.get(order_number=order_number, user=request.user)
    return render(request, 'orders/order_confirmation.html', {'order': order})


@login_required
def order_detail(request, order_number):
    order = Order.objects.get(order_number=order_number, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def order_list(request):
    orders = request.user.orders.all()
    return render(request, 'orders/order_list.html', {'orders': orders})
