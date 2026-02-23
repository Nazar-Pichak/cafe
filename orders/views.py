from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.urls import reverse
from django.db.models import Count
from django.http import JsonResponse

from .models import Order, Table, DrinkType, Drink
from .forms import OrderForm


def home(request):
    tables = Table.objects.all().order_by("number")
    return render(request, "orders/home.html", {"tables": tables})


def table_detail(request, table_id):
    table = get_object_or_404(Table, id=table_id)
    orders = Order.objects.filter(table=table).order_by("-created_at")
    drinks = Drink.objects.all()
    drink_types = DrinkType.objects.select_related("drink", "type").all()

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.table = table
            order.save()
            return redirect("table_detail", table_id=table.id)
    else:
        form = OrderForm()
    
    # Update order statuses based on time from the "table_detail.html" page    
    for order in orders:
        order.update_status_by_time()
        # Save any status changes into the database
        order.save()

    return render(request, "orders/table_detail.html", {
        "table": table,
        "orders": orders,
        "form": form,
        "drinks": drinks,
        "drink_types": drink_types,
    })


@login_required
def staff_dashboard(request):
    # Load tables with at least one order
    tables = (
        Table.objects
        .annotate(order_count=Count("order"))
        .filter(order_count__gt=0) 
        .prefetch_related(Prefetch("order_set",queryset=Order.objects.select_related("drink", "drink_type").order_by("-created_at")
            )
        )
    )
    
    # Generate QR code URLs for each table
    for table in tables:
        table.qr_url = request.build_absolute_uri(
            reverse("table_detail", args=[table.id])
        )
        
    # Update order statuses based on time from the "staff_dashboard.html" page
    for table in tables:
        for order in table.order_set.all():
            order.update_status_by_time()
            # Save any status changes into the database
            order.save()  
    

    if request.method == "POST":
        order_id = request.POST.get("order_id")
        action = request.POST.get("action")

        order = Order.objects.get(id=order_id)

        if action == "accept":
            order.accept_order()
        elif action == "reject":
            order.reject_order()
        elif action == "complete":
            order.complete_order()

        order.save()
        return redirect("staff_dashboard")

    return render(request, "orders/staff_dashboard.html", {"tables": tables})
