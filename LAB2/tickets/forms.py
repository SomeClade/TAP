from django import forms
from .models import Ticket

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['title', 'equipment', 'description', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Например, принтер не печатает'}),
            'equipment': forms.TextInput(attrs={'placeholder': 'Модель или инвентарный номер'}),
            'description': forms.Textarea(attrs={'rows': 5}),
        }

class TicketFilterForm(forms.Form):
    q = forms.CharField(label='Поиск', required=False, max_length=200, widget=forms.TextInput(attrs={'placeholder': 'Название, оборудование или описание'}))
    status = forms.ChoiceField(label='Статус', required=False, choices=[('', 'Все статусы'), *Ticket.Status.choices])
