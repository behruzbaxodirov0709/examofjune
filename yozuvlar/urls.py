from django.urls import path
from . import views

urlpatterns = [
    path("yozuvlar/", views.article_list, name="article_list"),
    path("mualliflar/", views.author_list, name="author_list"),
]