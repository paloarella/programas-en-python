from django.shortcuts import render, redirect
from .forms import UserRegisterForm
from django.contrib import messages

#Vista para Registrar y Crear un Nuevo Usuario utilizando el Formulario 
def register_view(request):
    if request.method=='POST':
        form=UserRegisterForm(request.POST) #datos del forms se guardarán en el objeto form
        if form.is_valid():
            form.save() #guarda en la bd
            username=form.cleaned_data.get('username')
            messages.success(request, f"Usuario dado de alta {username}")
            return redirect('login') #redirige a la página de login tras el registro
    else:
        form=UserRegisterForm()
    return render(request, 'accounts/register.html', {'form':form})

