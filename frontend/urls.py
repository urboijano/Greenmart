from django.urls import path
from . import views
from .dashboard_view import dashboard

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('register/', views.register_view, name='register'),
    path('', views.index, name='index'),
    path('api/test/', views.api_test, name='api_test'),
    # System CRUD
    path('systems/', views.SystemListView.as_view(), name='system-list'),
    path('systems/add/', views.SystemCreateView.as_view(), name='system-add'),
    path('systems/<int:pk>/', views.SystemDetailView.as_view(), name='system-detail'),
    path('systems/<int:pk>/edit/', views.SystemUpdateView.as_view(), name='system-edit'),
    path('systems/<int:pk>/delete/', views.SystemDeleteView.as_view(), name='system-delete'),
    # Product CRUD
    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('products/add/', views.ProductCreateView.as_view(), name='product-add'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('products/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product-edit'),
    path('products/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product-delete'),
    # POS Sale
    path('pos/sale/', views.pos_sale_view, name='pos-sale'),
    path('sales/', views.SaleListView.as_view(), name='sale-list'),
    path('sales/<int:pk>/', views.SaleDetailView.as_view(), name='sale-detail'),
]
