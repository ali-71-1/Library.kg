from django.urls import path
from . import views

urlpatterns = [
    path('', views.Book_View.as_view(), name='book'),
    path('book_detail/<int:id>/', views.BookListDetailView.as_view(), name='book_detail'),
    path('book_detail/<int:id>/update/', views.UpdateBookView.as_view(), name='book_update'),
    path('book_detail/<int:id>/delete/', views.DeleteBookView.as_view(), name='book_delete'),
    path('about_me/', views.AboutMeView.as_view(), name='about'),
    path('favorite_writers/', views.FavoriteWritersView.as_view(), name='favorite'),
    path('current_datetime/', views.CurrentDateTimeView.as_view(), name='datetime'),
    path('create_book/', views.CreateBookView.as_view(), name='create_book'),
    path('search/', views.SearchView.as_view(), name='search'),
]
