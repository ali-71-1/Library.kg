from django.urls import path
from . import views

urlpatterns = [
    path('cloth_list/', views.ClothListView.as_view(), name='cloth_list'),
]