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
from django.views.generic.edit import CreateView
from .forms import PostForm

class PostView(CreateView):  # Создаём свой класс, наследуем его от CreateView
    # C какой формой будет работать этот view-класс
    form_class = PostForm  

    # Какой шаблон применить для отображения веб-формы
    template_name = 'posts/index.html'  

    # Куда переадресовать пользователя после того, как он отправит форму
    success_url = '/'




# def indexi(request):
#     author = User.objects.get(username='leo')
#     start_date = datetime.date(1854, 7, 7)
#     end_date = datetime.date(1854, 7, 21)
#     keyword = "утро"
#     posts = Post.objects.filter(
#             author=author,
#             text__icontains=keyword,
#             pub_date__gte=start_date,
#             pub_date__lte=end_date,
#         ).order_by('-pub_date')[:10]

#     return render(request, "posts/index.html", {"posts": posts})

def index(request):
    keyword = request.GET.get("q", None)
    if keyword:
        posts = Post.objects.select_related('author', 'group').filter(text__contains=keyword).order_by('-pub_date')[:10]  
    else:
        posts = Post.objects.select_related('author', 'group').all()

    context = {
                'posts': posts,
                'keyword': keyword,
            }
    return render(request, 'posts/index.html', context)


# def index(request):
#     keyword = request.GET.get("q", None)
#     if keyword:
#         posts = Post.objects.select_related('author', 'group').filter(text__contains=keyword)
#     else:
#         posts = None

#     return render(request, "index.html", {"posts": posts, "keyword": keyword})


def group_posts(request, group_name):
    group = get_object_or_404(Group, slug=group_name)
    posts = Post.objects.filter(group=group)
    context = {
        'posts': posts,
    }
    return render(request, 'posts/index.html', context)