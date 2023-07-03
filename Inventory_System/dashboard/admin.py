from django.contrib import admin
from .models import Product, Order, Info
# from django.contrib.auth.models import Group

admin.site.site_header = 'SkinCare Admin Panel'

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','quantity',)
    list_filter = ['name']

# Register your models here.
admin.site.register(Product, ProductAdmin)
admin.site.register(Order)
admin.site.register(Info)
# admin.site.unregister(Group)