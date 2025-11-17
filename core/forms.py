from django.forms import ModelForm
from core.models import Expense
from django import forms

class ExpenseForm(ModelForm):
    class Meta:
        model = Expense
        fields = ["name","amount"]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter amount'})
        }

