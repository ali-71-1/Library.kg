from django.shortcuts import render
from cloth.models import Cloth


def cloth_list_view(request):
    if request.method == "GET":
        clothes = Cloth.objects.all()
    return render(request, 'cloth_list.html', {'clothes': clothes})