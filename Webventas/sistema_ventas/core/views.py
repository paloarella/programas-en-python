from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Cliente
from django.urls import reverse_lazy #permite redireccionar a la plantilla por el nombre
#emojipedia

#Lógica de la Aplicación
class HomeView(ListView):
    model=Cliente
    template_name="index.html"
    paginate_by=5 #5 registros por página

class ClienteCreateView(CreateView):
    model=Cliente
    template_name='cliente_create.html'
    fields=['nombre_completo', 'email', 'telefono', 'direccion', 'estado'] #que tengan el mismo nombre que en models
    success_url=reverse_lazy('core:home')

class ClienteDetailView(DetailView):
    model=Cliente
    template_name='cliente_detail.html'

class ClienteDeleteView(DeleteView): #vista basada en clase
    model=Cliente
    template_name="confirm_cliente_delete.html"
    success_url=reverse_lazy('core:home')

class ClienteUpdateView(UpdateView):
    model=Cliente
    template_name='cliente_create.html'
    fields=['nombre_completo', 'email', 'telefono', 'direccion', 'estado']

    def get_context_data(self, **kwargs): #trabajar con context para tener argumentos/data precargada
        context=super().get_context_data(**kwargs)
        context['edit']=True #variable de tipo global
        return context
