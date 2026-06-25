from django.db import models

# Create your models here.
class olx(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    price = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name
class a(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    price = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name
class a2(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    price = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name

class graficcard(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    price = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name
class chikens(models.Model):
    name=models.CharField(max_length=100)
    text=models.TextField()
    price = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    def __str__(self):
        return self.name


class Egg(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(blank=True)
    price = models.IntegerField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    def __str__(self):
        return self.name


class Rooster(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(blank=True)
    price = models.IntegerField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    def __str__(self):
        return self.name


class Fighter(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(blank=True)
    price = models.IntegerField(blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    def __str__(self):
        return self.name


class Car(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField(blank=True, null=True)
    mileage = models.IntegerField(blank=True, null=True)
    price = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.make} {self.model} ({self.year})"

