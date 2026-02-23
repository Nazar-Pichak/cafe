from django import forms
from .models import Order, Drink, DrinkType

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['drink', 'drink_type', 'customer_name']
        widgets = {
            'drink': forms.Select(attrs={'onchange': 'updateTypes()'}),
            'drink_type': forms.Select(),
            'customer_name': forms.TextInput(attrs={'placeholder': 'Zadejte své jméno'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # load all drinks and drink types for the dropdowns
        self.fields['drink'].queryset = Drink.objects.all()
        self.fields['drink_type'].queryset = DrinkType.objects.all()
