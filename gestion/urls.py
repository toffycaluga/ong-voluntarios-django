from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Voluntarios
    path('voluntarios/', views.voluntario_list, name='voluntario_list'),
    path('voluntarios/crear/', views.voluntario_create, name='voluntario_create'),
    path('voluntarios/<int:pk>/editar/', views.voluntario_update, name='voluntario_update'),
    path('voluntarios/<int:pk>/eliminar/', views.voluntario_delete, name='voluntario_delete'),

    # Eventos
    path('eventos/', views.evento_list, name='evento_list'),
    path('eventos/crear/', views.evento_create, name='evento_create'),
    path('eventos/<int:pk>/editar/', views.evento_update, name='evento_update'),
    path('eventos/<int:pk>/eliminar/', views.evento_delete, name='evento_delete'),
]
