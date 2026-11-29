from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem

def cart_items(request):
    cart = request.session.get("cart", {})
    items, total = [], 0
    for pid, qty in cart.items():
        p = Product.objects.filter(pk=pid).first()
        if p:
            sub = p.price * qty
            items.append({"product": p, "qty": qty, "sub": sub})
            total += sub
    return items, total

def product_list(request):
    return render(request, "store/list.html", {"products": Product.objects.all()})

def product_detail(request, pk):
    return render(request, "store/detail.html", {"p": get_object_or_404(Product, pk=pk)})

@require_POST
def cart_add(request, pk):
    get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session["cart"] = cart
    messages.success(request, "Added to cart!")
    return redirect("cart")

@require_POST
def cart_remove(request, pk):
    cart = request.session.get("cart", {})
    cart.pop(str(pk), None)
    request.session["cart"] = cart
    return redirect("cart")

def cart_view(request):
    items, total = cart_items(request)
    return render(request, "store/cart.html", {"items": items, "total": total})

@login_required
def checkout(request):
    items, total = cart_items(request)
    if not items:
        return redirect("cart")
    if request.method == "POST":
        order = Order.objects.create(user=request.user, address=request.POST["address"], total=total)
        for i in items:
            OrderItem.objects.create(order=order, product=i["product"], quantity=i["qty"], price=i["product"].price)
        request.session["cart"] = {}
        messages.success(request, f"Order #{order.id} placed successfully!")
        return redirect("orders")
    return render(request, "store/checkout.html", {"items": items, "total": total})

@login_required
def orders(request):
    return render(request, "store/orders.html", {"orders": Order.objects.filter(user=request.user).order_by("-created")})

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})
