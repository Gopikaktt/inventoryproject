from django.shortcuts import render
from django.db.models import F, Q
from .models import Product, Category
from django.contrib.auth.decorators import login_required
from app1.forms import UserRegisterForm,UserLoginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

@login_required(login_url='login')
def product_list(request):
    # Get search query from GET request
    search_query = request.GET.get('search', '')

    # Fetch all products
    products = Product.objects.all()

    # Apply search filter if provided
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | Q(sku__icontains=search_query)
        )

    # Summary calculations
    total_products = products.count()
    low_stock_items = products.filter(quantity__lte=F('low_stock_threshold')).count()
    total_categories = Category.objects.count()

    context = {
        'products': products,
        'total_products': total_products,
        'low_stock_items': low_stock_items,
        'total_categories': total_categories,
        'search_query': search_query,  # for showing in search input
    }
    return render(request, 'product_list.html', context)


# views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import ProductForm

@login_required(login_url='login')
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully!")
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form, 'title': 'Add Product'})

def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'product_form.html', {'form': form, 'title': 'Edit Product'})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, f'Product "{product.name}" has been deleted successfully.')
        return redirect('product_list')  # make sure your product list URL name is 'product_list'
    
    return render(request, 'confirm_delete.html', {'product': product})

# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Category
from .forms import CategoryForm

@login_required(login_url='login')
def category_list(request):
    form = CategoryForm()
    categories = Category.objects.all()

    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category added successfully!")
            return redirect('category_list')

    context = {
        'categories': categories,
        'form': form,
    }
    return render(request, 'category_list.html', context)


from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.contrib.auth.forms import UserCreationForm

class UserRegisterView(View):
    def get(self, request):
        form = UserRegisterForm()
        return render(request,'signup.html',{'form':form})
    
    def post(self,request):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)
            return redirect("login")
        else:
            return redirect("signup")

class UserLoginView(View):
    def get(self, request):
        form=UserLoginForm()
        return render(request,'login.html',{'form':form})
    
    def post(self,request):
        username=request.POST.get("username")
        pasw=request.POST.get("password")
        res=authenticate(request,username=username,password=pasw)
        if res:
            login(request,res)
            return redirect("product_list")
        else:
            return redirect("login")


class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("login")
    

# views.py
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from .models import Product
from .serializers import ProductSerializer

class ProductListAPI(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

class ProductDetailAPI(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]



from .models import Category
from .serializers import CategorySerializer

class CategoryListAPI(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]



from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

class ProductStockUpdateAPI(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
        
        quantity = request.data.get("quantity")
        if quantity is None:
            return Response({"error": "Quantity is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            quantity = int(quantity)
        except ValueError:
            return Response({"error": "Quantity must be an integer"}, status=status.HTTP_400_BAD_REQUEST)
        
        if quantity < 0:
            return Response({"error": "Quantity cannot be negative"}, status=status.HTTP_400_BAD_REQUEST)
        
      
        product.quantity = quantity
        product.save()
        
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
