# views: reference models module to avoid name shadowing
from django.shortcuts import render, redirect
from . import models
# Create your views here.
def salom(request):
    return render(request,'salom.html')

def index(request):
    # Redirect the main index to the cars listing (car marketplace)
    return redirect('cars')
def RTX(request):
    return render(request,'RTX.html')
def car(request):
    context = {
        'cards': models.graficcard.objects.all(),
    }
    return render(request,'car.html', context)
def index2(request):
    context={
        'product': models.graficcard.objects.all(),
       
    }
    return render(request,'index2.html', context)
def chikens(request):
    context = {
        'chikens': models.chikens.objects.all(),
    }
    return render(request, 'chikens.html', context)


def eggs(request):
    context = {
        'eggs': models.Egg.objects.all(),
    }
    return render(request, 'eggs.html', context)


def roosters(request):
    context = {
        'roosters': models.Rooster.objects.all(),
    }
    return render(request, 'roosters.html', context)


def fighters(request):
    context = {
        'fighters': models.Fighter.objects.all(),
    }
    return render(request, 'fighters.html', context)


def cars(request):
    context = {
        'cars': models.Car.objects.order_by('-created_at').all(),
    }
    return render(request, 'cars.html', context)


def car_detail(request, pk):
    try:
        car = models.Car.objects.get(pk=pk)
    except models.Car.DoesNotExist:
        car = None
    return render(request, 'car_detail.html', {'car': car})


