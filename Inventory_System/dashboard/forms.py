from django import forms
from .models import Product, Order


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','category','quantity', 'store']
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Name"}),
            "category":  forms.Select(attrs={"placeholder": "Category"}),
            "quantity": forms.NumberInput(attrs={"placeholder": "Quantity"}),    
        }
        


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = ['product', 'order_quantity', 'store']