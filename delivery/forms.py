from django import forms
from .models import DeliveryModel

class DeliverForm(forms.ModelForm):
    class Meta:
        model = DeliveryModel
        fields = '__all__'
        widgets = {
            'username' : forms.TextInput(attrs={'readonly':'readonly'})
        }