from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ('subtotal',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('total', 'created_at', 'updated_at')
    inlines = [OrderItemInline]

    def save_model(self, request, obj, form, change):
        if not change:  # Se for um novo objeto
            obj.user = request.user
        super().save_model(request, obj, form, change)
