from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return HttpResponse('Вы на главной странице')
# Create your views here.


def grow_posts(request, group_name):
    return HttpResponse(f'Вы на странице группы {group_name}')
