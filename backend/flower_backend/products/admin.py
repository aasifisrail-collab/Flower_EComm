
from django.contrib import admin
from .models import Product, Order, OrderItem
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'is_active')
    list_filter = ('category', 'is_active')

# --------------------
# ORDER ADMIN (NEW)
# --------------------
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'price', 'quantity')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('id', 'user__email')
    ordering = ('-created_at',)

    # allows status change directly in list view
    list_editable = ('status',)

    inlines = [OrderItemInline]