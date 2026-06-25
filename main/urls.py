from django.urls import path
from .views import salom,index,RTX,car,index2,chikens,eggs,roosters,fighters,cars,car_detail
urlpatterns = [
    path('salom/', salom, name='salom'),   
    path('index/', index, name='index'), 
    path('RTX/', RTX, name='RTX'),
    path('car/', car, name='car'),
    path('index2/', index2, name='index2'),
    path('chikens/', chikens, name='chikens'),
    path('eggs/', eggs, name='eggs'),
    path('roosters/', roosters, name='roosters'),
    path('fighters/', fighters, name='fighters'),
    path('cars/', cars, name='cars'),
    path('cars', cars),
    path('cars/<int:pk>/', car_detail, name='car_detail'),
    path('cars/<int:pk>', car_detail),
]
