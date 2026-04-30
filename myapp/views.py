from django.shortcuts import render

# Create your views here.

#new project

from django.http import HttpResponse

def first(request):
    return HttpResponse("First page")

def second(request):
    return HttpResponse("Second page")

