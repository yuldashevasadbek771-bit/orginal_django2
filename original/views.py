from django.shortcuts import render

# Create your views here.


def home_page(request):
    context = {}
    return render(request, 'asosiy.html', context)

def cars(request):
    context = {}
    return render(request, 'cars.html', context)

def books(request):
    context = {}
    return render(request, 'books.html', context)

def person(request):
    context = {}
    return render(request, 'person.html', context)
