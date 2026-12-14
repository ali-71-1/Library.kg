from django.shortcuts import render, get_object_or_404, redirect
import datetime
from django.http import HttpResponse
import book
from book.models import Book
from book.forms import BookForm
from django.core.paginator import Paginator
from django.db.models import F

from django.views import generic



class SearchView(generic.ListView):
    template_name = 'book_list'
    context_object_name = 'books'
    model = Book

    def get_queryset(self):
        return self.model.objects.filter(title__icontains=self.request.GET.get('q'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q')
        return context

# def search_view(request):
#     query = request.GET.get('q', '')
#     if query:
#         books = Book.objects.filter(title__icontains=query)
#     else:
#         return HttpResponse('Книга не найден!')
#     return render(request, 'book_list', {'books': books})




class CreateBookView(generic.CreateView):
    template_name = 'create_book.html'
    form_class = BookForm
    success_url = '/'

    def form_valid(self, form):
        return super(CreateBookView, self).form_valid(form=form)



#добавление
# def create_book_view(request):
#     if request.method == 'POST':
#         form_obj = BookForm(request.POST, request.FILES)
#         if form_obj.is_valid():
#             form_obj.save()
#             return redirect('/')
#     else:
#         form_obj = BookForm()
#     return render(request, 'create_book.html', {'form': form_obj})







class UpdateBookView(generic.UpdateView):
    template_name = 'update_book.html'
    form_class = BookForm
    success_url = '/'
    context_object_name = 'book_id'
    model = Book

    def get_object(self, **kwargs):
        book_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=book_id)
    
    def form_valid(self, form):
        return super(UpdateBookView, self).form_valid(form=form)


# #изменение
# def update_book_view(request, id):
#     book_id = get_object_or_404(Book, id=id)
#     if request.method == 'POST':
#         form_obj = BookForm(request.POST, request.FILES, instance=book_id)
#         if form_obj.is_valid():
#             form_obj.save()
#             return redirect('/')
#     else:
#         form_obj = BookForm(instance=book_id)
#     return render(request, 'update_book.html', {'form': form_obj, 
#                                                 'book_id': book_id})



class DeleteBookView(generic.DeleteView):
    template_name = 'confirm_delete.html'
    success_url = '/'
    model = Book
    context_object_name = 'book_id'

    def get_object(self, **kwargs):
        book_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id=book_id)


# #удаление 
# def delete_book_view(request, id):
#     book_id = get_object_or_404(Book, id=id)
#     book_id.delete()
#     return redirect('/')




class BookListDetailView(generic.DetailView):
    template_name = 'book_detail'
    context_object_name = 'book_id'
    model = Book
    pk_url_kwarg = 'id'

    def get_object(self, queryset = None):
        obj = super().get_object(queryset)
        request = self.request
        views_book = request.session.get('viewed_book', [])

        if obj.pk not in views_book:
            self.model.objects.filter(pk=obj.pk).update(views=F('views')+1)
            views_book.append(obj.pk)
            request.session['viewed_book'] = views_book
            obj.refresh_from_db()
        return obj



# def book_list_view(request, id):
#     if request.method == 'GET':
#         book_id = get_object_or_404(Book, id=id)
#         views_book = request.session.get('viewed_book', [])
#         if id not in views_book:
#             book_id.views = F('views') + 1
#             book_id.save()
#             book_id.refresh_from_db()
#         views_book.append(id)
#         request.session['viewed_book'] = views_book
#         return render(request, 'book_detail', {'book_id': book_id})




class Book_View(generic.ListView):
    template_name = 'book_list'
    context_object_name = 'books'
    paginate_by = 4
    model = Book
    ordering = ['-id']

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['books'] = context['page_obj']
        return context



# def book_view(request):
#     if request.method == 'GET':
#         books = Book.objects.all().order_by('-id')books'
#         paginator_book = Paginator(books, 4)
#         page = request.GET.get('page')
#         page_obj = paginator_book.get_page(page)
#         return render(request, 'book_list', {'books': page_obj})



class AboutMeView(generic.View):
    def get(self, request):
        return HttpResponse('Привет, меня зовут Мухаммадали, мне 18 лет, '
                            'моя цель стать лучшим бэкенд-разработчиком.')






# def about_me(request):
#     if request.method == 'GET':
#         return HttpResponse(
#             'Привет, меня зовут Мухаммадали, мне 18 лет, '
#             'моя цель стать лучшим бэкенд-разработчиком.'
#         )


class FavoriteWritersView(generic.TemplateView):
    template_name = 'favorite_writers.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['writers'] = [
            'Чингиз Айтматов',
            'Алыкул Осмонов',
            'Төлөгөн Касымбеков',
            'Түгөлбай Сыдыкбеков',
            'Зуура Сооронбаева',
        ]
        return context


class CurrentDateTimeView(generic.TemplateView):
    template_name = 'current_datetime.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['now'] = datetime.datetime.now()
        return context



# def favorite_writers(request):
#     if request.method == 'GET':
#         writers = [
#             'Чингиз Айтматов',
#             'Алыкул Осмонов',
#             'Төлөгөн Касымбеков',
#             'Түгөлбай Сыдыкбеков',
#             'Зуура Сооронбаева',
#         ]
#         return HttpResponse('<br>'.join(writers))


# def current_datetime(request):
#     if request.method == 'GET':
#         now = datetime.datetime.now()
#         return HttpResponse(now.strftime('%d.%m.%Y %H:%M:%S'))
