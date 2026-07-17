from django.contrib import admin
from .models import Profile, OrderAddress


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'city', 'state', 'country', 'created_at']
    search_fields = ['user__username', 'user__email']


@admin.register(OrderAddress)
class OrderAddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'city', 'state', 'is_default']
