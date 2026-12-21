# from django.shortcuts import render, get_object_or_404
# from django.http import HttpResponse
# from .models import Post, Group


# def index(request):
#     # Одна строка вместо тысячи слов на SQL:
#     # в переменную posts будет сохранена выборка из 10 объектов модели Post,
#     # отсортированных по полю pub_date по убыванию (от больших значений к меньшим)
#     posts = Post.objects.order_by('-pub_date')[:10]
#     # В словаре context отправляем информацию в шаблон
#     context = {
#         'posts': posts,
#     }
#     return render(request, 'posts/index.html', context)


# def group_posts(request, group_name):  # если будет ошибка замени на grow_posts
#     # group = Group.objects.filter(slug=group_name).first()
#     group = get_object_or_404(Group, slug=group_name)
#     # if group is None:
#     #     return HttpResponse('Нет такой группы', status=404)

#     posts = Post.objects.filter(group=group)
#     context = {
#         'posts': posts
#     }
#     return render(request, 'posts/index.html', context)

import datetime

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from .models import Post, Group, User


def index(request):
    author = User.objects.get(username='leo')
    start_date = datetime.date(1854, 7, 7)
    end_date = datetime.date(1854, 7, 21)
    keyword = "утро"
    posts = Post.objects.filter(
            author=author,
            text__icontains=keyword,
            pub_date__gte=start_date,
            pub_date__lte=end_date,
        ).order_by('-pub_date')[:10]

    return render(request, "posts/index.html", {"posts": posts})


def group_posts(request, group_name):
    group = get_object_or_404(Group, slug=group_name)
    posts = Post.objects.filter(group=group)
    context = {
        'posts': posts,
    }
    return render(request, 'posts/index.html', context)