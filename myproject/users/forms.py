from django import forms
from .models import User

class UserRegistrationForm(forms.ModelForm):
    confirm_password=forms.CharField(widget=forms.PasswordInput(),label="Confirmar Contraseña")
    class Meta:
        model=User
        fields=['name', 'email', 'password']
        widgets={ #característica de password, que aparezca en asteriscos
            'password':forms.PasswordInput()
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        
        if User.objects.filter(email=email).exists(): #verificar si existe un usuario con ese email
            raise forms.ValidationError("Este correo electrónico ya está registrado")
        return email
        
    def clean_password(self):
        password = self.cleaned_data.get('password')
        name = self.cleaned_data.get('name')
        email = self.cleaned_data.get('email')
        
        #validaciones
        if password and len(password) <8 :#validad longitud de contraseña
            raise forms.ValidationError("La contraseña debe tener al menos 8 carácteres")
        
        if name and name.lower() in password.lower(): #validar que la contraseña no tenga el nombre del usuario
            raise forms.ValidationError("La contraseña no debe contener partes de tu nombre")
        
        if email and email.split('a')[0].lower() in password.lower(): #validar que la contraseña no tenga partes del correo electrónico
            raise forms.ValidationError("La contraseña no debe contener partes de tu correo electrónico")
        
        
        return password
        
    def clean(self): #self para poder utilizar los atributos
        cleaned_data=super().clean() #verifica que los atributos cumplan con sus características
        password = cleaned_data.get("password")
        confirm_password=cleaned_data.get("confirm_password")
        
        if password and confirm_password:
            if password != confirm_password: #validación personalizada para ambas contraseñas
                raise forms.ValidationError("Passwords no son iguales")
        return cleaned_data 

