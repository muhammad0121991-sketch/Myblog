from django import forms
from .models import Car


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['title', 'make', 'model', 'year', 'price', 'description', 'image_url']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
