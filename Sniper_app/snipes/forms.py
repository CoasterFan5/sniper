from django import forms

from .models import Snipe


class CreateSnipeForm(forms.ModelForm):
    class Meta:
        fields = ["imageData"]
