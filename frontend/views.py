from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import redirect
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        errors = {}
        if password1 != password2:
            errors['password'] = 'Passwords do not match.'
        if User.objects.filter(username=username).exists():
            errors['username'] = 'Username already exists.'
        if User.objects.filter(email=email).exists():
            errors['email'] = 'Email already exists.'
        if not errors:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect('/')
        return render(request, 'register.html', {'form': {'errors': errors}})
    return render(request, 'register.html', {'form': {}})

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login as auth_login
def index(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('/dashboard/')
        return render(request, 'index.html', {'form': form})
    else:
        form = AuthenticationForm()
    return render(request, 'index.html', {'form': form})
from django import forms
from django.forms import formset_factory
from django.shortcuts import redirect, render
from django.http import JsonResponse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import System, Product, Sale, SaleItem

# Sales History View
class SaleListView(LoginRequiredMixin, ListView):
    model = Sale
    template_name = 'sale_list.html'
    context_object_name = 'sales'
    ordering = ['-date']

# POS Sale Form
class SaleItemForm(forms.Form):
    product = forms.ModelChoiceField(queryset=Product.objects.none())
    quantity = forms.IntegerField(min_value=1, initial=1)

    def __init__(self, *args, **kwargs):
        system = kwargs.pop('system', None)
        super().__init__(*args, **kwargs)
        if system:
            self.fields['product'].queryset = Product.objects.filter(system=system, stock__gt=0)
        else:
            self.fields['product'].queryset = Product.objects.none()

class SaleForm(forms.Form):
    system = forms.ModelChoiceField(queryset=System.objects.all())

def pos_sale_view(request):
    SaleItemFormSet = formset_factory(SaleItemForm, extra=1, can_delete=True)
    if request.method == 'POST':
        sale_form = SaleForm(request.POST)
        system = None
        if sale_form.is_valid():
            system = sale_form.cleaned_data['system']
        formset = SaleItemFormSet(request.POST, form_kwargs={'system': system})
        if sale_form.is_valid() and formset.is_valid():
            sale = Sale.objects.create(system=system)
            for form in formset:
                if form.cleaned_data and not form.cleaned_data.get('DELETE', False):
                    product = form.cleaned_data['product']
                    quantity = form.cleaned_data['quantity']
                    if product.stock >= quantity:
                        SaleItem.objects.create(
                            sale=sale,
                            product=product,
                            quantity=quantity,
                            price=product.price
                        )
                        product.stock -= quantity
                        product.save()
            return redirect('sale-detail', pk=sale.pk)
    else:
        sale_form = SaleForm()
        formset = SaleItemFormSet()
    return render(request, 'pos_sale.html', {'sale_form': sale_form, 'formset': formset})

class SaleDetailView(LoginRequiredMixin, DetailView):
    model = Sale
    template_name = 'sale_detail.html'
    context_object_name = 'sale'

# Product CRUD views
class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        system_id = self.request.GET.get('system')
        qs = super().get_queryset()
        if system_id:
            qs = qs.filter(system_id=system_id)
        return qs

class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    fields = ['system', 'name', 'price', 'stock']
    template_name = 'product_form.html'
    success_url = reverse_lazy('product-list')
    permission_required = 'frontend.add_product'

class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    fields = ['system', 'name', 'price', 'stock']
    template_name = 'product_form.html'
    success_url = reverse_lazy('product-list')
    permission_required = 'frontend.change_product'

class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'product_confirm_delete.html'
    success_url = reverse_lazy('product-list')
    permission_required = 'frontend.delete_product'

class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'
def index(request):
    return render(request, 'index.html')
def api_test(request):
    return JsonResponse({'message': 'API is working!'})

# CRUD views for System (Inventory Management)
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import System

class SystemListView(LoginRequiredMixin, ListView):
    model = System
    template_name = 'system_list.html'
    context_object_name = 'systems'

class SystemCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = System
    fields = ['name', 'description']
    template_name = 'system_form.html'
    success_url = reverse_lazy('system-list')
    permission_required = 'frontend.add_system'

class SystemUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = System
    fields = ['name', 'description']
    template_name = 'system_form.html'
    success_url = reverse_lazy('system-list')
    permission_required = 'frontend.change_system'

class SystemDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = System
    template_name = 'system_confirm_delete.html'
    success_url = reverse_lazy('system-list')
    permission_required = 'frontend.delete_system'

class SystemDetailView(LoginRequiredMixin, DetailView):
    model = System
    template_name = 'system_detail.html'
    context_object_name = 'system'
