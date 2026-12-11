from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_view, name='book'),
    path('book_detail/<int:id>/', views.book_list_view, name='book_detail'),
    path('book_detail/<int:id>/update/', views.update_book_view, name='book_update'),
    path('book_detail/<int:id>/delete/', views.delete_book_view, name='book_delete'),
    path('about_me/', views.about_me, name='about'),
    path('favorite_writers/', views.favorite_writers, name='favorite'),
    path('current_datetime/', views.current_datetime, name='datetime'),
    path('create_book/', views.create_book_view, name='create_book'),
    path('search/', views.search_view, name='search'),
]
