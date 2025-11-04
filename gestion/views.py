from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Voluntario, Evento
from .forms import VoluntarioForm, EventoForm

def dashboard(request):
    voluntarios = Voluntario.objects.order_by('-fecha_registro')[:5]
    eventos = Evento.objects.order_by('-fecha')[:5]
    context = {
        'voluntarios': voluntarios,
        'eventos': eventos,
    }
    return render(request, 'gestion/dashboard.html', context)

# VOLUNTARIO CRUD
def voluntario_list(request):
    qs = Voluntario.objects.all().order_by('-fecha_registro')
    return render(request, 'gestion/voluntarios/list.html', {'voluntarios': qs})

def voluntario_create(request):
    if request.method == 'POST':
        form = VoluntarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voluntario creado con éxito.')
            return redirect('gestion:voluntario_list')
    else:
        form = VoluntarioForm()
    return render(request, 'gestion/voluntarios/form.html', {'form': form, 'titulo': 'Crear voluntario'})

def voluntario_update(request, pk):
    voluntario = get_object_or_404(Voluntario, pk=pk)
    if request.method == 'POST':
        form = VoluntarioForm(request.POST, instance=voluntario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Voluntario actualizado.')
            return redirect('gestion:voluntario_list')
    else:
        form = VoluntarioForm(instance=voluntario)
    return render(request, 'gestion/voluntarios/form.html', {'form': form, 'titulo': 'Editar voluntario'})

def voluntario_delete(request, pk):
    voluntario = get_object_or_404(Voluntario, pk=pk)
    if request.method == 'POST':
        voluntario.delete()
        messages.success(request, 'Voluntario eliminado.')
        return redirect('gestion:voluntario_list')
    return render(request, 'gestion/voluntarios/confirm_delete.html', {'obj': voluntario})

# EVENTO CRUD
def evento_list(request):
    qs = Evento.objects.all().order_by('-fecha')
    return render(request, 'gestion/eventos/list.html', {'eventos': qs})

def evento_create(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento creado con éxito.')
            return redirect('gestion:evento_list')
    else:
        form = EventoForm()
    return render(request, 'gestion/eventos/form.html', {'form': form, 'titulo': 'Crear evento'})

def evento_update(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento actualizado.')
            return redirect('gestion:evento_list')
    else:
        form = EventoForm(instance=evento)
    return render(request, 'gestion/eventos/form.html', {'form': form, 'titulo': 'Editar evento'})

def evento_delete(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado.')
        return redirect('gestion:evento_list')
    return render(request, 'gestion/eventos/confirm_delete.html', {'obj': evento})
