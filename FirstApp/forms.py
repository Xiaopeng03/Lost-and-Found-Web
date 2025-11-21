from django import forms
from .models import firstModel,Picture

class firstForm(forms.ModelForm):
    class Meta:
        model= firstModel
        fields=('__all__')

class pictureForm(forms.ModelForm):
    class Meta:
        model= Picture
        fields=('__all__')