from django.urls import path
from . import views

urlpatterns = [
    path('product_list/', views.product_list_view),
    path('product_detail/<int:id>/', views.product_detail_view),
]