from django.contrib import messages
from django.db.models import F
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProductForm
from .models import CATEGORIES, LOW_STOCK, Product


def product_list(request):
    form = ProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        product = form.save()
        messages.success(request, f"Saved {product.name}.")
        return redirect("product_list")

    products = Product.objects.all()  # filtered in the browser

    return render(request, "inventory/product_list.html", {
        "products": products, "form": form, "q": request.GET.get("q", ""),
        "categories": [c for c, _ in CATEGORIES],
        "total": Product.objects.count(),
        "low": Product.objects.filter(quantity__gt=0, quantity__lte=LOW_STOCK).count(),
        "out": Product.objects.filter(quantity=0).count(),
    })


def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Updated {product.name}.")
        return redirect("product_list")
    return render(request, "inventory/product_edit.html", {"form": form})


@require_POST
def change_stock(request, pk):
    delta = 1 if request.POST.get("delta") == "1" else -1
    rows = Product.objects.filter(pk=pk)
    if delta < 0:
        rows = rows.filter(quantity__gt=0)  # never below zero
    rows.update(quantity=F("quantity") + delta)
    product = get_object_or_404(Product, pk=pk)
    label, css = product.status
    return JsonResponse({"quantity": product.quantity, "label": label, "css": css})


@require_POST
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, f"Deleted {product.name}.")
    return redirect("product_list")
