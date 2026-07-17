from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from .models import Product, Category, Brand, Review, Wishlist


def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]
    new_arrivals = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    sale_products = Product.objects.filter(is_active=True, compare_price__isnull=False).exclude(compare_price=0)[:8]
    categories = Category.objects.filter(is_active=True, parent__isnull=True)[:8]
    context = {
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'sale_products': sale_products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)


def product_list(request):
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.filter(is_active=True)
    brands = Brand.objects.filter(is_active=True)

    query = request.GET.get('q')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    cat_slug = request.GET.get('category')
    if cat_slug:
        products = products.filter(category__slug=cat_slug)

    brand_slug = request.GET.get('brand')
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)

    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    sort = request.GET.get('sort', '-created_at')
    if sort in ['price', '-price', '-created_at', '-rating', '-sold', 'name']:
        products = products.order_by(sort)

    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    context = {
        'products': products,
        'categories': categories,
        'brands': brands,
        'query': query or '',
        'current_sort': sort,
    }
    return render(request, 'store/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(category=product.category, is_active=True).exclude(id=product.id)[:4]
    reviews = product.reviews.all()[:10]
    avg_rating = product.reviews.aggregate(avg=Avg('rating'))['avg'] or 0
    in_wishlist = False
    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()

    if request.method == 'POST' and request.user.is_authenticated:
        rating = int(request.POST.get('rating', 5))
        comment = request.POST.get('comment', '')
        if comment:
            Review.objects.update_or(
                user=request.user, product=product,
                defaults={'rating': rating, 'comment': comment}
            )
            return redirect('store:product_detail', slug=slug)

    context = {
        'product': product,
        'related_products': related_products,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'in_wishlist': in_wishlist,
    }
    return render(request, 'store/product_detail.html', context)


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    subcategories = category.children.filter(is_active=True)

    sort = request.GET.get('sort', '-created_at')
    if sort in ['price', '-price', '-created_at', '-rating', '-sold']:
        products = products.order_by(sort)

    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    context = {
        'category': category,
        'products': products,
        'subcategories': subcategories,
        'current_sort': sort,
    }
    return render(request, 'store/category_detail.html', context)


def search(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(is_active=True)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(brand__name__icontains=query))
    else:
        products = Product.objects.none()

    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    context = {'products': products, 'query': query}
    return render(request, 'store/search.html', context)


def toggle_wishlist(request, product_id):
    if not request.user.is_authenticated:
        return redirect('accounts:login')
    product = get_object_or_404(Product, id=product_id)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        wishlist.delete()
    return redirect(request.META.get('HTTP_REFERER', 'store:home'))
