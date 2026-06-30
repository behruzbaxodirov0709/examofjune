from django.shortcuts import render

from . import models

def article_list(request):
    articles = models.Article.objects.all()
    return render(
        request=request,
        template_name='yozuvlar/yozuvlar_royxati.html',
        context={
            'articles':articles
        }
    )

def author_list(request):
    authors = models.Author.objects.all()
    return render(
        request=request,
        template_name='yozuvlar/mualliflar_royxati.html',
        context={
            'authors':authors
        }

    )