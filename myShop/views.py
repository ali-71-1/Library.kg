from django.shortcuts import render, get_object_or_404
from .models import Product
from django.views import generic


class ProductListView(generic.ListView):
    model = Product
    template_name = 'myShop/product_list.html'
    context_object_name = 'products'
    ordering = ['-id']


# def product_list_view(request):
#     if request.method == 'GET':
#         products = Product.objects.all().order_by('-id')
#         return render(request, 'myShop/product_list.html', {'products': products})

class ProductDetailView(generic.DetailView):
    model = Product
    template_name = 'myShop/product_detail.html'
    context_object_name = 'product_id'
    pk_url_kwarg = 'id'




# def product_detail_view(request, id):
#     if request.method == 'GET':
#         product_id = get_object_or_404(Product, id=id)
#         return render(request, 'myShop/product_detail.html', {'product_id': product_id})