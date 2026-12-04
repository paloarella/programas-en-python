from django.shortcuts import render, redirect
from .forms import UserRegistrationForm

def register(request):
    if request.method == "POST":
        form=UserRegistrationForm(request.POST) #todos los datos se guardarán en el objeto POST
        if form.is_valid():
            form.save()
            return redirect("success")
        else:
            print(form.errors) #Muestra los errores en la consola
    else:
        form=UserRegistrationForm() #por cada uno de los campos va a generar una caja de texto
    return render(request,'users/register.html',{'form':form})

def success(request):
    return render(request, 'users/success.html')