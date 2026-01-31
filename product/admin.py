from django.contrib import admin
from .models import Product, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug', 'active')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('active',)
    search_fields = ('title',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'active', 'category')
    list_filter = ('active', 'category')
    search_fields = ('title', 'description')
