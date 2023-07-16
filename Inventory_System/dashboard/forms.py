from django import forms
from .models import Product, Order, Info


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','quantity', 'store', 'description', 'brand']
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Name"}),
            "brand": forms.TextInput(attrs={"placeholder": "Brand"}),
            # "category":  forms.Select(attrs={"placeholder": "Category"}),
            "store":  forms.Select(attrs={"placeholder": "Store"}),
            "quantity": forms.NumberInput(attrs={"placeholder": "Quantity"}),    
            "description": forms.Textarea(attrs={"placeholder": "Description"}),    
        }


class InfoForm(forms.ModelForm):
    class Meta:
        model = Info
        fields = "__all__"
        widgets = {
            "general": forms.Textarea(attrs={'class': 'form-control'}),    
        }
        


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = ['product', 'order_quantity', 'store', "type_of_request"]