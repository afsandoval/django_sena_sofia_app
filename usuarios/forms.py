# usuarios/forms.py
from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):

    class Meta:
        model = Usuario
        fields = [
            'documento',
            'nombre',
            'apellido',
            'correo_personal',
            'telefono',
            'direccion',
            'estado',
        ]

        labels = {
            'documento': 'Número de Documento',
            'nombre': 'Nombres',
            'apellido': 'Apellidos',
            'correo_personal': 'Correo Electrónico Personal',
            'telefono': 'Teléfono / Celular',
            'direccion': 'Dirección de Residencia',
            'estado': 'Usuario Activo en el Sistema',
        }

        widgets = {
            'documento': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 1052345678',
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Andrés Felipe',
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Sandoval Higuera',
            }),
            'correo_personal': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'usuario@correo.com',
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 3101234567',
            }),
            'direccion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Calle 15 # 10-20, Tunja',
            }),
            # Checkbox con estilo Switch de Bootstrap 5 para el BooleanField 'estado'
            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
        }

# Validación personalizada en el servidor para asegurar solo dígitos.

    def clean_documento(self):
        documento = self.cleaned_data.get('documento')
        if documento and not documento.isdigit():
            raise forms.ValidationError("El número de documento debe contener únicamente dígitos.")
        return documento
    
    