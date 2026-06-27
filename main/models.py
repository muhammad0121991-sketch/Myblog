from django.db import models


class Car(models.Model):
	title = models.CharField(max_length=200)
	make = models.CharField(max_length=100, blank=True)
	model = models.CharField(max_length=100, blank=True)
	year = models.PositiveIntegerField(null=True, blank=True)
	price = models.DecimalField(max_digits=12, decimal_places=2)
	description = models.TextField(blank=True)
	image_url = models.URLField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.title} - {self.make} {self.model} ({self.year})"
