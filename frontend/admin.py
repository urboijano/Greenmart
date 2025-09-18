from django.contrib import admin
from .models import System, Product, Sale, SaleItem

@admin.register(System)
class SystemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'created_at', 'updated_at')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'system', 'price', 'stock')
    list_filter = ('system',)

class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 0

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('id', 'system', 'date', 'total')
    list_filter = ('system', 'date')
    inlines = [SaleItemInline]
