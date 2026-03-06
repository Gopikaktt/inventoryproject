"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', views.product_list, name='product_list'),
     path('products/add/', views.add_product, name='add_product'),
    path('products/<int:pk>/edit/', views.edit_product, name='edit_product'),
     path('products/<int:id>/delete/', views.delete_product, name='delete_product'),
     path('categories/', views.category_list, name='category_list'),
     path('accounts/login/', views.UserLoginView.as_view(), name='login'),
    path('logout',views.LogoutView.as_view(),name='logout'),
       path('accounts/signup/', views.UserRegisterView.as_view(), name='signup'),

        path('api/products/', views.ProductListAPI.as_view(), name='api_products_list'),
    path('api/products/<int:pk>/', views.ProductDetailAPI.as_view(), name='api_products_detail'),
    path('api/categories/', views.CategoryListAPI.as_view(), name='api_category_list'),
     path('api/products/<int:pk>/update-stock/', views.ProductStockUpdateAPI.as_view(), name='api_product_update_stock'),

]
