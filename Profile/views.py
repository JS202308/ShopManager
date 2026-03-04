from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

from Products.models import Product
from .models import Customuser
from .forms import CustomuserCreationForm, LoginForm, AddressForm

# Create your views here.

def index(request):
    products =  Product.objects.all()

    return render(request, 'index.html', {
        'products': products,
    })


def sign_up(request: HttpRequest):
    if request.method == "POST":
        form = CustomuserCreationForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request=request, message="Вітаємо з реєстарцією!")
            return redirect("index")
        else:
            messages.error(request, f"Помилки: {form.errors}")
    return render(request, "sign_up.html", dict(form=CustomuserCreationForm()))

def sign_in(request: HttpRequest):
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data.get("username"),
                password=form.cleaned_data.get("password")
            )
            if user:
                login(request=request, user=user)
                messages.success(request, "Вітаємо в нашій системі")
                return redirect("index")
            else:
                messages.error(request,"невірний логін або пароль")
        else:
            messages.error(request, form.errors)
    return render(request, "login.html", dict(form=LoginForm()))

@login_required
def add_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            messages.success(request, "Адресу успішно додано!")
            return redirect('checkout:checkout')  # одразу на чекаут
        else:
            messages.error(request, "Перевірте дані")
    else:
        form = AddressForm()

    return render(request, 'add_address.html', {'form': form})

def log_out(request: HttpRequest):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, "Ви успішно вийшли з облікового запису")
        return redirect("index")