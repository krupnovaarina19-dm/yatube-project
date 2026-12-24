from django.urls import path
from . import views
from django import forms

app_name = 'posts'
urlpatterns = [
    path('', views.PostView.as_view(), name='index'),
    path('', views.index, name='index'),
    path('group/<slug:group_name>', views.group_posts, name='group_posts')
]
# from django.urls import path
# from posts import views


