from django.shortcuts import render, get_object_or_404
import datetime
from django.http import HttpResponse
from book.models import Book


def book_list_view(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(Book, id=id)
        return render(request, 'book_detail', {'book_id': book_id})



def book_view(request):
    if request.method == 'GET':
        books = Book.objects.all().order_by('-id')
        return render(request, 'book_list', {'books': books})




def about_me(request):
    if request.method == 'GET':
        return HttpResponse(
            'Привет, меня зовут Мухаммадали, мне 18 лет, '
            'моя цель стать лучшим бэкенд-разработчиком.'
        )


def favorite_writers(request):
    if request.method == 'GET':
        writers = [
            'Чингиз Айтматов',
            'Алыкул Осмонов',
            'Төлөгөн Касымбеков',
            'Түгөлбай Сыдыкбеков',
            'Зуура Сооронбаева',
        ]
        return HttpResponse('<br>'.join(writers))


def current_datetime(request):
    if request.method == 'GET':
        now = datetime.datetime.now()
        return HttpResponse(now.strftime('%d.%m.%Y %H:%M:%S'))
