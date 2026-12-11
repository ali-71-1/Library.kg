from django.shortcuts import render, get_object_or_404, redirect
import datetime
from django.http import HttpResponse
import book
from book.models import Book
from book.forms import BookForm
from django.core.paginator import Paginator
from django.db.models import F

def search_view(request):
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        return HttpResponse('Книга не найден!')
    return render(request, 'book_list', {'books': books})






#добавление
def create_book_view(request):
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/')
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
            return redirect('/')
    else:
        form_obj = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form_obj, 
                                                'book_id': book_id})


#удаление 
def delete_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    book_id.delete()
    return redirect('/')





def book_list_view(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(Book, id=id)



        views_book = request.session.get('viewed_book', [])
        if id not in views_book:
            book_id.views = F('views') + 1
            book_id.save()
            book_id.refresh_from_db()
        views_book.append(id)
        request.session['viewed_book'] = views_book






        
        return render(request, 'book_detail', {'book_id': book_id})



def book_view(request):
    if request.method == 'GET':
        books = Book.objects.all().order_by('-id')

        paginator_book = Paginator(books, 4)
        page = request.GET.get('page')
        page_obj = paginator_book.get_page(page)

        return render(request, 'book_list', {'books': page_obj})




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
