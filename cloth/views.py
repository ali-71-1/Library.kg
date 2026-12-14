from django.shortcuts import render
from cloth.models import Cloth
from django.views import generic

class ClothListView(generic.ListView):
    model = Cloth
    template_name = 'cloth_list.html'
    context_object_name = 'clothes'



# def cloth_list_view(request):
#     if request.method == "GET":
#         clothes = Cloth.objects.all()
#     return render(request, 'cloth_list.html', {'clothes': clothes})