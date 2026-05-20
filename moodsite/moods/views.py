from django.shortcuts import render
from django.http import HttpResponse

def last_mood(request):
    return HttpResponse("Django работает. Здесь будет последняя запись настроения.")
# Create your views here.
