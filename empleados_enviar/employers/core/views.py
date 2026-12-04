from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Employer
from .forms import EnviarCorreoForm
from django.core.mail import send_mail

def listar_empleados(request):
    empleados=Employer.objects.all() #traer todos los objetos que tiene la tabla
    context = {
        "empleados": empleados
    }
    return render(request, 'empleados/listar_empleados.html', context)

def enviar_correo(request):
    if request.method=='POST':
        form=EnviarCorreoForm(request.POST) #datos recogidos de POST se guardan en el objeto forms
        if form.is_valid():
            asunto=form.cleaned_data['asunto']
            mensaje=form.cleaned_data['mensaje']
            correo_destino=request.POST['correo_empleado']
            
            send_mail(asunto, mensaje, 'python.curso.cc@gmail.com',[correo_destino])
            return JsonResponse({'status':'success', 'message':'Correo enviado correctamente'}) #mensaje que se muestra si todo sale bien
        return JsonResponse({'status':'error', 'message':'Error al enviar el correo'})
    return JsonResponse({'status':'error', 'message':'Método no permitido'}, status=405)
