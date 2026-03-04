from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import DetailView

from .models import Category, Product, Image
from .forms import CategoryForm, ProductForm, ImageForm

@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request=request, message="Ваша категорія була додана!")
            return redirect("index")
        else:
            messages.error(request, "Перевірте правильність заповнення форми.")
    else:
        form = CategoryForm()

    return render(request, "add_category.html", {"form": form})


@login_required
def Product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, "Товар успішно додано!")
            return redirect("index")  
        else:
            messages.error(request, "Помилка при створенні товару.")
    else:
        form = ProductForm()

    return render(request, "add_product.html", {"form": form})


@login_required
def add_product_images(request, slug):
    if not request.user.is_staff: 
        
        messages.error(request, "У вас немає прав додавати фотографії до товарів")
        return redirect("products:product_detail", slug=slug)

    product = get_object_or_404(Product, slug=slug)

    if request.method == 'POST':
        form = ImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save(commit=False)
            image.product = product
            image.save()
            messages.success(request, "Фото успішно додано до товару!")
            return redirect("products:product_detail", slug=product.slug)
        else:
            messages.error(request, "Не вдалося додати фото.")
    else:
        form = ImageForm()

    existing_images = product.images.all()

    return render(request, "add_product_images.html", {
        "form": form,
        "product": product,
        "existing_images": existing_images,
    })

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)

    context = {
        'product': product,
        'images': product.images.all()
    }

    return render(request, 'product_detail.html', context)


@login_required
def product_delete(request, slug):
    if not request.user.is_staff:
        messages.error(request, "У вас немає прав для видалення товарів.")
        return redirect("products:product_detail", slug=slug)

    product = get_object_or_404(Product, slug=slug)

    if request.method == "POST":
        product_name = product.name
        product.delete()
        messages.success(request, f"Товар «{product_name}» успішно видалено.")
        return redirect("index")  
    
    messages.warning(request, "Видалення можливе тільки через форму на сторінці товару.")
    return redirect("index", slug=slug)