from django.contrib import admin
from .models import Cigarette

@admin.register(Cigarette)
class CigaretteAdmin(admin.ModelAdmin):
    """香烟管理后台配置"""
    list_display = ('name', 'brand', 'purchase_price', 'sale_price', 'stock', 'specification', 'created_at')
    list_filter = ('brand', 'specification')
    search_fields = ('name', 'brand')
    ordering = ('-created_at',)
