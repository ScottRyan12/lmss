from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem
from store.models import Product


def get_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return cart


def cart_detail(request):
    cart = get_cart(request)
    items = cart.items.select_related('product').all()
    context = {
        'cart': cart,
        'items': items,
        'subtotal': cart.total,
        'shipping': 0 if cart.total >= 100 else 9.99,
        'tax': round(cart.total * 0.08, 2),
    }
    context['grand_total'] = round(context['subtotal'] + context['shipping'] + context['tax'], 2)
    return render(request, 'cart/cart_detail.html', context)


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = get_cart(request)
    quantity = int(request.POST.get('quantity', 1))

    if quantity > product.stock:
        messages.error(request, f'Only {product.stock} items available.')
        return redirect(request.META.get('HTTP_REFERER', 'store:product_detail', slug=product.slug))

    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += quantity
    else:
        item.quantity = quantity
    item.save()
    messages.success(request, f'{product.name} added to cart.')
    return redirect('cart:cart_detail')


def update_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    quantity = int(request.POST.get('quantity', 1))
    if quantity <= 0:
        item.delete()
    elif quantity <= item.product.stock:
        item.quantity = quantity
        item.save()
    else:
        messages.error(request, f'Only {item.product.stock} items available.')
    return redirect('cart:cart_detail')


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.info(request, 'Item removed from cart.')
    return redirect('cart:cart_detail')
