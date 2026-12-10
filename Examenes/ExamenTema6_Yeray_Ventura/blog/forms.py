from django import forms
from datetime import date, timedelta
from .models import Promocion,Producto,Usuario

class PromocionEliminarForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = [
            'nombre', 'descripcion', 'producto', 'usuario',
            'descuento', 'fecha_inicio', 'fecha_fin', 'esta_activa'
        ]
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.disabled = True

class PromocionCrearForm(forms.ModelForm):
    class Meta:
        model = Promocion
        fields = [
            'nombre', 'descripcion', 'producto', 'usuario',
            'descuento', 'fecha_inicio', 'fecha_fin', 'esta_activa'
        ]
        labels = {
            'nombre': 'Nombre de la intervención',
            'descripcion': 'Descripción',
            'descuento': 'Descuento(0-10)',
            'fecha_programada': 'Fecha programada',
            'fecha_recuperacion': 'Fecha de recuperación',
            'activo': 'Estado activo',
            'producto': 'Producto',
            'usuario': 'Usuarios asignados',
        }
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        super().clean()

        nombre = self.cleaned_data.get('nombre')
        descripcion = self.cleaned_data.get('descripcion')
        descuento = self.cleaned_data.get('desvcuento')
        fecha_inicio = self.cleaned_data.get('fecha_inicio')
        fecha_fin = self.cleaned_data.get('fecha_fin')

        if nombre and Promocion.objects.filter(nombre=nombre).exists():
            self.add_error('nombre', 'Ya existe una intervención con ese nombre.')

        if descripcion and len(descripcion) >= 100:
            self.add_error('descripcion', 'La descripción debe tener al menos 100 caracteres.')

        if descuento is not None and not (0 <= descuento <= 10):
            self.add_error('nivel_riesgo', 'El nivel de riesgo debe estar entre 0 y 10.')

        if fecha_inicio and fecha_fin and fecha_inicio >= fecha_fin:
            self.add_error('fecha_inicio', 'Debe ser anterior a la fecha de fin.')
            self.add_error('fecha_fin', 'Debe ser posterior a la fecha inicio.')

        hoy = date.today()
        if fecha_fin and fecha_fin < hoy:
            self.add_error('fecha_fin', 'Debe ser igual o posterior a hoy.')

        return self.cleaned_data

class BusquedaAvanzadaPromocionForm(forms.Form):
    texto = forms.CharField(required=False, label='Nombre o descripción', help_text='Mínimo 3 caracteres')
    apto = forms.MultipleChoiceField(
        choices=Promocion.OPCIONES_APTO,
        required=False,
        label='Estado apto',
        widget=forms.CheckboxSelectMultiple,
    )
    riesgo_min = forms.IntegerField(required=False, label='Riesgo mínimo')
    riesgo_max = forms.IntegerField(required=False, label='Riesgo máximo')
    fecha_desde = forms.DateField(required=False, label='Fecha desde', widget=forms.DateInput(attrs={'type': 'date'}))
    fecha_hasta = forms.DateField(required=False, label='Fecha hasta', widget=forms.DateInput(attrs={'type': 'date'}))
    productos = forms.ModelMultipleChoiceField(queryset=Producto.objects.all(), required=False, label='prodyucto')
    usuario = forms.ModelMultipleChoiceField(queryset=Usuario.objects.all(), required=False, label='usuario')
    no_completadas = forms.BooleanField(required=False, label='Solo no completadas')

    def clean(self):
        super().clean()

        texto = self.cleaned_data.get('texto')
        apto = self.cleaned_data.get('apto')
        fecha_inicio = self.cleaned_data.get('fecha_desde')
        fecha_fin = self.cleaned_data.get('fecha_hasta')
        usuarios = self.cleaned_data.get('animales')
        producto = self.cleaned_data.get('animales')


        if texto and len(texto) < 3:
            self.add_error('texto', 'Debes introducir al menos 3 caracteres.')

        if fecha_inicio and fecha_fin and fecha_fin < fecha_inicio:
            self.add_error('fecha_desde', 'La fecha desde no puede ser posterior a la fecha hasta.')
            self.add_error('fecha_hasta', 'La fecha hasta no puede ser anterior a la fecha desde.')
        return self.cleaned_data
