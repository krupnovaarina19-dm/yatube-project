from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    # return HttpResponse('Вы на главной странице')
    template = 'index.html'
    tittle = 'string'
    context = {
        'tittle': tittle
    }
    return render(request, template, context)
   
# Create your views here.


def grow_posts(request, group_name):
    return HttpResponse(f'Вы на странице группы {group_name}')
