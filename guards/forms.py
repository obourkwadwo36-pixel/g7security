from django import forms
from .models import Guard

class GuardForm(forms.ModelForm):
    class Meta:
        model = Guard
        fields = ['user', 'phone', 'address', 'shift']
