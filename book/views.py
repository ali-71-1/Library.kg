from django.shortcuts import render, get_object_or_404, redirect
import datetime
from django.http import HttpResponse
import book
from book.models import Book
from book.forms import BookForm



#добавление
def create_book_view(request):
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book_list/')
    else:
        form_obj = BookForm()
    return render(request, 'create_book.html', {'form': form_obj})


#изменение
def update_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book_list/')
    else:
        form_obj = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form_obj, 
                                                'book_id': book_id})


#удаление 
def delete_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    book_id.delete()
    return redirect('/book_list/')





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
