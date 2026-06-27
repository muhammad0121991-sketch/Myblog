from django.contrib import admin
from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
	list_display = ('title', 'make', 'model', 'year', 'price')
	search_fields = ('title', 'make', 'model')
