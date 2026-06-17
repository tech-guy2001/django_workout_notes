from .models import demetable
from django import forms
class StudentForm(forms.ModelForm):
    class Meta:
        model = demetable
        fields = '__all__'
        