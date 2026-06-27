from django.shortcuts import render, get_object_or_404, redirect

from .models import Car
from .forms import CarForm


def car_list(request):
	cars = Car.objects.order_by('-created_at')
	return render(request, 'main/car_list.html', {'cars': cars})


def car_detail(request, pk):
	car = get_object_or_404(Car, pk=pk)
	return render(request, 'main/car_detail.html', {'car': car})


def car_create(request):
	if request.method == 'POST':
		form = CarForm(request.POST)
		if form.is_valid():
			car = form.save()
			return redirect('car_detail', pk=car.pk)
	else:
		form = CarForm()
	return render(request, 'main/car_form.html', {'form': form})
