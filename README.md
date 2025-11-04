# ONG Voluntarios — CRUD Django (M7_AE6_ABPRO)

Aplicación web en **Django 5** para gestionar **Voluntarios** y **Eventos** de una organización sin fines de lucro. Implementa CRUD completo, relación **Many‑To‑Many** (voluntarios asignados a eventos), templates con **Bootstrap 5**, protección **CSRF** y panel de **admin**.

## Características

- CRUD Voluntarios (crear, listar, editar, eliminar).
- CRUD Eventos (crear, listar, editar, eliminar).
- Relación M2M: asignación de voluntarios a eventos.
- Dashboard con últimos voluntarios y próximos eventos.
- Bootstrap 5 y mensajes flash.
- Admin configurado (búsqueda, filtros y selección múltiple).
- SQLite por defecto (sin dependencias externas).


## Rutas principales

- `GET /` → Dashboard
- **Voluntarios**
  - `GET /gestion/voluntarios/` → listado
  - `GET|POST /gestion/voluntarios/crear/` → crear
  - `GET|POST /gestion/voluntarios/<id>/editar/` → editar
  - `GET|POST /gestion/voluntarios/<id>/eliminar/` → confirmar y eliminar
- **Eventos** (idéntico patrón)
  - `GET /gestion/eventos/`
  - `GET|POST /gestion/eventos/crear/`
  - `GET|POST /gestion/eventos/<id>/editar/`
  - `GET|POST /gestion/eventos/<id>/eliminar/`

## Mejora de UX/UI de Formularios

Para mejorar la experiencia de uso y apariencia de los formularios (inputs consistentes, mensajes de error visibles, layout responsivo y etiquetas claras), se recomienda:

1. **Widgets con clases Bootstrap** en `forms.py` para asignar `.form-control`, `.form-select`, placeholders y atributos de accesibilidad.
2. **Parcial de plantilla** `templates/gestion/includes/form_fields.html` que renderiza cada campo con su etiqueta, ayuda y errores bajo el patrón de Bootstrap 5.
3. **Layouts responsivos** en `form.html` con grillas (`row`/`col`) y secciones claras.
4. **Validación visual** usando el script sugerido por Bootstrap para `was-validated`.
5. **Botonera fija** en la tarjeta (sticky) para facilitar la acción principal “Guardar”.

### 1) `gestion/forms.py` (extracto sugerido)

```python
from django import forms
from .models import Voluntario, Evento

class BaseBootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css = field.widget.attrs.get('class', '')
            if isinstance(field.widget, (forms.Select, forms.SelectMultiple)):
                field.widget.attrs['class'] = (css + ' form-select').strip()
            else:
                field.widget.attrs['class'] = (css + ' form-control').strip()
            # Accesibilidad & placeholders
            field.widget.attrs.setdefault('aria-describedby', f'{name}-help')
            if not field.widget.attrs.get('placeholder'):
                field.widget.attrs['placeholder'] = field.label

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
```

### 2) Parcial `templates/gestion/includes/form_fields.html`

```html
{% for field in form.visible_fields %}
  <div class="mb-3">
    <label for="{{ field.id_for_label }}" class="form-label fw-semibold">{{ field.label }}{% if field.field.required %} <span class="text-danger">*</span>{% endif %}</label>
    {{ field }}
    {% if field.help_text %}
      <div id="{{ field.name }}-help" class="form-text">{{ field.help_text|safe }}</div>
    {% endif %}
    {% for error in field.errors %}
      <div class="invalid-feedback d-block">{{ error }}</div>
    {% endfor %}
  </div>
{% endfor %}
```

### 3) Formularios `form.html` (Voluntarios/Eventos)

Use la misma estructura en ambos, cambiando el enlace “volver a lista”. Ejemplo para **Voluntarios**:

```html
{% extends 'gestion/base.html' %}
{% block title %}{{ titulo }}{% endblock %}
{% block content %}
<h1 class="h3 mb-3">{{ titulo }}</h1>

<div class="card shadow-sm">
  <div class="card-body">
    <form method="post" novalidate class="needs-validation">
      {% csrf_token %}

      <div class="row">
        <div class="col-md-6">
          {% include 'gestion/includes/form_fields.html' with form=form %}
        </div>
      </div>

      <div class="d-flex gap-2 pt-2 sticky-bottom bg-white border-top" style="z-index: 1;">
        <button type="submit" class="btn btn-primary px-4">Guardar</button>
        <a href="{% url 'gestion:voluntario_list' %}" class="btn btn-outline-secondary">Cancelar</a>
      </div>
    </form>
  </div>
</div>

<script>
(() => {
  'use strict';
  const forms = document.querySelectorAll('.needs-validation');
  Array.from(forms).forEach(form => {
    form.addEventListener('submit', event => {
      if (!form.checkValidity()) {
        event.preventDefault();
        event.stopPropagation();
      }
      form.classList.add('was-validated');
    }, false);
  });
})();
</script>
{% endblock %}
```

Para **Eventos**, cambie el enlace de “Cancelar” a `{% url 'gestion:evento_list' %}` y mantenga el resto.

### 4) Confirmaciones de eliminación

Añada contexto visual claro y botones con énfasis:

```html
<div class="alert alert-warning d-flex align-items-center" role="alert">
  <div>
    Esta acción es <strong>irreversible</strong>. ¿Seguro que deseas eliminar <strong>{{ obj }}</strong>?
  </div>
</div>
```




⌨️ con ❤️ por [Abraham Lillo](https://github.com/toffycaluga)