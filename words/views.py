from django.http import HttpRequest, HttpResponse, HttpResponseNotFound
from django.shortcuts import render
from django.views.generic import ListView

from words.models import Word

def index(request: HttpRequest) -> HttpResponse:
    words = Word.objects.all()
    return render(request, 'words/index.html', {
        'words': words
    })

def show(request: HttpRequest, id: int) -> HttpResponse:
    word = Word.objects.filter(id=id).first()
    if word is None:
        return HttpResponseNotFound()
    
    return render(request, 'words/show.html', {'word': word})