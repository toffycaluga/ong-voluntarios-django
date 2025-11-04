# gestion/forms.py
from django import forms
from .models import Voluntario, Evento

class BaseBootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = field.widget.attrs.get('class', '')
            # Selects usan form-select; el resto form-control
            if isinstance(field.widget, (forms.Select, forms.SelectMultiple)):
                field.widget.attrs['class'] = (css + ' form-select').strip()
            else:
                field.widget.attrs['class'] = (css + ' form-control').strip()
            # Accesibilidad + placeholders
            field.widget.attrs.setdefault('aria-describedby', f'{name}-help')
            field.widget.attrs.setdefault('placeholder', field.label)

class VoluntarioForm(BaseBootstrapModelForm):
    class Meta:
        model = Voluntario
        fields = ['nombre', 'email', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'maxlength': 255}),
            'email': forms.EmailInput(),
            'telefono': forms.TextInput(attrs={'maxlength': 15, 'inputmode': 'tel'}),
        }

class EventoForm(BaseBootstrapModelForm):
    class Meta:
        model = Evento
        fields = ['titulo', 'descripcion', 'fecha', 'voluntarios']
        widgets = {
            'titulo': forms.TextInput(attrs={'maxlength': 255}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'voluntarios': forms.SelectMultiple(attrs={'size': 8}),
        }
