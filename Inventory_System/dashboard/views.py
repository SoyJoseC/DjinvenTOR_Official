from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required 
from .models import Info, Product, Order
from .forms import ProductForm, OrderForm, InfoForm
from user.forms import ProfileUpdateForm, UserUpdateForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.generic import CreateView, ListView, DeleteView, UpdateView,DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
import collections
from django.db.models import Q

# Create your views here.
@login_required()
def index(request):
    if not request.user.is_staff:
        return redirect("dashboard-product")
    orders = Order.objects.all()
    products = Product.objects.all()
    orders_count = orders.count()
    product_count = products.count()
    workers_count = User.objects.all().count()
    general_info = Info.objects.all()

    if request.method=='POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user
            instance.save()
            return redirect('dashboard-index')
    else:
        form = OrderForm()
    context = {
        'orders': orders,
        'form' : form,
        'products' : products ,
        'product_count' : product_count,
        'orders_count' : orders_count,
        'workers_count' : workers_count,
        'general_info': general_info
    }
    return render(request, 'dashboard/index.html',context)

@login_required()
def staff(request):
    items = ()
    orders = ()
    condition_1 = Q(is_superuser=False)
    workers_count = 0
    product_count = 0
    orders_count = 0
    general_info = ()
    form = OrderForm()
    general_info = ''
    if request.user.is_staff:
        workers = User.objects.filter(condition_1) #ORM
        items = Product.objects.all()
        orders_count = Order.objects.all().count()
        workers_count = workers.count()
        product_count = items.count()
        general_info = Info.objects.all()
    else: 
        match request.user.profile.store:
            case "PLT" as st:
                print(request.user.profile.store)
                workers = User.objects.filter(profile=request.user.profile & condition_1)
                items = Product.objects.filter(store=st)

                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()
                product_count = items.count()
                general_info = ()
            case "BC" as st:
                workers = User.objects.filter(profile=request.user.profile & condition_1)
                items = Product.objects.filter(store=st)

                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()

                # workers_count = User.objects.filter(store=st).count()
                product_count = items.count()
                general_info = ()

            case _:
                items = ()
                orders = ()
                workers = ()
                workers_count = 0
                product_count = 0
                orders_count = 0
                general_info = ()
                form = OrderForm()
                general_info = ()


    context = {
        'workers': workers,
        'workers_count' : workers_count,
        'orders_count' : orders_count,
        'product_count' : product_count,
        'general_info': general_info
    }
    return render(request, 'dashboard/staff.html', context)

@login_required()
def staff_detail(request,pk):
    workers = User.objects.get(id=pk)
    workers_count = 0
    product_count = 0
    orders_count = 0
    general_info = ()
    
    general_info = ''
    if request.user.is_staff:
        workers = User.objects.all() #ORM
        items = Product.objects.all()
        orders_count = Order.objects.all().count()
        workers_count = workers.count()
        product_count = items.count()
        general_info = Info.objects.all()

    context = {
        'workers': workers,
        'workers_count' : workers_count,
        'orders_count' : orders_count,
        'product_count' : product_count,
        'general_info': general_info
    }
    return render(request, 'dashboard/staff_detail.html',context)

@login_required()
def staff_update(request, pk):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=User.objects.get(pk=pk))
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=User.objects.get(pk=pk).profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('dashboard-staff')
    else:
        user_form = UserUpdateForm(instance=User.objects.get(pk=pk))
        profile_form = ProfileUpdateForm(instance=User.objects.get(pk=pk).profile)
    context = {
        'user_form':user_form,
        'profile_form': profile_form,
    }
    return render(request, 'dashboard/staff_update.html', context)

@login_required()
def staff_delete(request, pk):
    item = User.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('dashboard-staff')
    return render(request, 'dashboard/staff_delete.html')

@login_required()
def product(request):
    form = ProductForm()
    condition_1 = Q(is_superuser=False)
    if request.method == 'POST':
        
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            product_name = form.cleaned_data.get('name')
            messages.success(request,f'{product_name} has been added.')
            return redirect('dashboard-product')
        else:
            form = ProductForm()
            
    if request.user.is_staff:
        items = Product.objects.all() #ORM
        # items = Product.objects.raw('SELECT * FROM dashboard_product')
        orders_count = Order.objects.all().count()
        workers_count = User.objects.filter(condition_1).count()
        product_count = items.count()
        general_info = Info.objects.all()
        
        
    elif not request.user.is_staff: 
        match request.user.profile.store:
            case "PLT" as st:
                print(request.user.profile.store)
                items = Product.objects.filter(store=st)
                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()
                product_count = items.count()
                general_info = ()
            case "BC" as st:
                items = Product.objects.filter(store=st)
                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()

                # workers_count = User.objects.filter(store=st).count()
                product_count = items.count()
                general_info = ()
            case _:
                items = ()
                orders = ()
                workers = ()
                workers_count = 0
                product_count = 0
                orders_count = 0
                general_info = ()
                form = OrderForm()
                general_info = ()



    
    context = {
        'items':items,
        'form': form,
        'workers_count': workers_count,
        'orders_count' : orders_count,
        'product_count' : product_count,
        'general_info': general_info
    }
    return render(request, 'dashboard/product.html',context)

@login_required()
def product_delete(request, pk):
    item = Product.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('dashboard-product')
    return render(request, 'dashboard/product_delete.html')

@login_required()
def product_update(request, pk):
    item = Product.objects.get(id=pk)
    if request.method=='POST':
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard-product')
    else:
        form = ProductForm(instance=item)
    context = {
        'form':form,
        'prod': item
    }
    return render(request, 'dashboard/product_update.html', context)

@login_required()
def order(request):
    condition_1 = Q(is_superuser=False)
    if request.user.is_staff:
        orders = Order.objects.all() #ORM
        items = Product.objects.all()
        orders_count = Order.objects.all().count()
        workers_count = User.objects.filter(condition_1).count()
        product_count = items.count()
        general_info = Info.objects.all()
    elif not request.user.is_staff: 
        match request.user.profile.store:
            case "PLT" as st:
                orders = Order.objects.filter(store=st)
                items = Product.objects.all()
                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()
                product_count = Product.objects.filter(store=st).count()
                general_info = ()
            case "BC" as st:
                orders = Order.objects.filter(store=st)
                items = Product.objects.all()
                orders_count = Order.objects.filter(store=st).count()
                workers_count = User.objects.filter(profile=request.user.profile & condition_1).count()

                # workers_count = User.objects.filter(store=st).count()
                product_count = Product.objects.filter(store=st).count()
                general_info = ()
            case _:
                items = ()
                orders = ()
                workers = ()
                workers_count = 0
                product_count = 0
                orders_count = 0
                general_info = ()
                form = OrderForm()
                general_info = ()



    if request.method == 'POST':
        # form = OrderForm(request.POST)
        # if form.is_valid():
        #     form.save()
        #     product_name = form.cleaned_data.get('name')
        #     messages.success(request,f'{product_name} has been added.')
        #     return redirect('dashboard-order')
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user
            instance.save()
            messages.success(request,f'Order has been added.')
            return redirect('dashboard-order')

    else:
        form = OrderForm()
    
    # Declaring namedtuple()
    Item = collections.namedtuple('Item', ['value', 'name'])
 
    
    context = {
        'items': items,
        'form': form,
        'orders': orders,
        'workers_count': workers_count,
        'orders_count' : orders_count,
        'product_count' : product_count,
        'general_info': general_info,
        'tor': [ 
            Item(value='preorder', name='Pre-Order'),
            Item(value='suggestion', name='Suggestion'),
            Item(value='restock', name='Restock'),
            
        #     # ('value'= 'preorder','name'= 'Pre-Order'),
        # ('value'= 'suggestion',
        #   'name'= 'Suggestion',),
        # ('value'= 'restock',
        #     'name'= 'Restock',)
        ]
    }
    return render(request, 'dashboard/order.html',context)


@login_required()
def order_delete(request, pk):
    item = Order.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('dashboard-order')
    return render(request, 'dashboard/product_delete.html')

@login_required()
def order_update(request, pk):
    item = Order.objects.get(id=pk)
    list = Order.objects.all()
    if request.method=='POST':
        form = OrderForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard-order')
    else:
        form = OrderForm(instance=item)
    context = {
        'form':form,
        'order': item,
        'list': list
    }
    return render(request, 'dashboard/order_update.html', context)
class InfoCreateView(LoginRequiredMixin, CreateView):
    model = Info
    form_class = InfoForm
    template_name = "dashboard/info.html"
    success_url = reverse_lazy('dashboard-index')


@login_required()
def info(request):
    form = InfoForm()
    general_info = Info.objects.all()
    condition_1 = Q(is_superuser=False)
    if request.method == 'POST':
        form = InfoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('info')
    else:
        form = InfoForm()

    if request.user.is_staff:
        items = Product.objects.all()
        orders_count = Order.objects.count()
        workers_count = User.objects.filter(condition_1).count()
        product_count = items.count()
    else:
        items = None
        orders_count = None
        workers_count = None
        product_count = None

    context = {
        'prod': items,
        'form': form,
        'workers_count': workers_count,
        'orders_count': orders_count,
        'product_count': product_count,
        'general_info': general_info,
    }
    return render(request, 'dashboard/info.html', context)

@login_required()
def info_delete(request, pk):
    item = Info.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('info')
    return render(request, 'dashboard/info_delete.html')

@login_required()
def info_update(request, pk):
    item = Info.objects.get(id=pk)
    if request.method=='POST':
        form = InfoForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('info')
    else:
        form = ProductForm(instance=item)
    context = {
        'form':form,
        'info': item
    }
    return render(request, 'dashboard/info_update.html', context)