from django.http import HttpRequest
from django.shortcuts import render
from django.views.generic import ListView

from words.models import Word

class WordListView(ListView):
    paginate_by = 1
    model = Word
    template_name = 'index.html'