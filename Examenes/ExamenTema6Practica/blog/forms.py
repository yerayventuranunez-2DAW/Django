from django import forms
from datetime import date, timedelta
from .models import Intervencion, Animal, Comentario, AplicacionMovil

# ==========================================
# MODELO 1: INTERVENCIÓN
# ==========================================

# 1. FORMULARIO SOLO PARA CREAR INTERVENCIÓN
class IntervencionCrearForm(forms.ModelForm):
    class Meta:
        model = Intervencion
        fields = [
            'nombre', 'descripcion', 'apto', 'nivel_riesgo',
            'fecha_programada', 'fecha_recuperacion', 'completada',
            'veterinario', 'animales'
        ]
        labels = {
            'nombre': 'Nombre de la intervención',
            'descripcion': 'Descripción (mínimo 100 caracteres)',
            'apto': 'Estado apto',
            'nivel_riesgo': 'Nivel de riesgo (0-10)',
            'fecha_programada': 'Fecha programada',
            'fecha_recuperacion': 'Fecha de recuperación',
            'completada': '¿Completada?',
            'veterinario': 'Veterinario responsable',
            'animales': 'Animales asignados',
        }
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'fecha_programada': forms.DateInput(attrs={'type': 'date'}),
            'fecha_recuperacion': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        super().clean()

        nombre = self.cleaned_data.get('nombre')
        descripcion = self.cleaned_data.get('descripcion')
        nivel_riesgo = self.cleaned_data.get('nivel_riesgo')
        fecha_programada = self.cleaned_data.get('fecha_programada')
        fecha_recuperacion = self.cleaned_data.get('fecha_recuperacion')
        animales = self.cleaned_data.get('animales')

        if nombre and Intervencion.objects.filter(nombre=nombre).exists():
            self.add_error('nombre', 'Ya existe una intervención con ese nombre.')

        if descripcion and len(descripcion) < 100:
            self.add_error('descripcion', 'La descripción debe tener al menos 100 caracteres.')

        if nivel_riesgo is not None and not (0 <= nivel_riesgo <= 10):
            self.add_error('nivel_riesgo', 'El nivel de riesgo debe estar entre 0 y 10.')

        if fecha_programada and fecha_recuperacion and fecha_programada >= fecha_recuperacion:
            self.add_error('fecha_programada', 'Debe ser anterior a la fecha de recuperación.')
            self.add_error('fecha_recuperacion', 'Debe ser posterior a la fecha programada.')

        hoy = date.today()
        if fecha_recuperacion and fecha_recuperacion < hoy:
            self.add_error('fecha_recuperacion', 'Debe ser igual o posterior a hoy.')

        fecha_limite = hoy - timedelta(days=180)
        if animales:
            for animal in animales:
                if animal.fecha_nacimiento > fecha_limite:
                    self.add_error('animales', f'El animal {animal.nombre} debe tener más de 6 meses.')
                    break

        return self.cleaned_data


# 2. FORMULARIO SOLO PARA ACTUALIZAR INTERVENCIÓN
class IntervencionActualizarForm(forms.ModelForm):
    class Meta:
        model = Intervencion
        fields = [
            'nombre', 'descripcion', 'apto', 'nivel_riesgo',
            'fecha_programada', 'fecha_recuperacion', 'completada',
            'veterinario', 'animales'
        ]
        labels = {
            'nombre': 'Nombre de la intervención',
            'descripcion': 'Descripción (mínimo 100 caracteres)',
            'apto': 'Estado apto',
            'nivel_riesgo': 'Nivel de riesgo (0-10)',
            'fecha_programada': 'Fecha programada',
            'fecha_recuperacion': 'Fecha de recuperación',
            'completada': '¿Completada?',
            'veterinario': 'Veterinario responsable',
            'animales': 'Animales asignados',
        }
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'fecha_programada': forms.DateInput(attrs={'type': 'date'}),
            'fecha_recuperacion': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        super().clean()

        nombre = self.cleaned_data.get('nombre')
        descripcion = self.cleaned_data.get('descripcion')
        nivel_riesgo = self.cleaned_data.get('nivel_riesgo')
        fecha_programada = self.cleaned_data.get('fecha_programada')
        fecha_recuperacion = self.cleaned_data.get('fecha_recuperacion')
        animales = self.cleaned_data.get('animales')

        if nombre:
            existe = Intervencion.objects.filter(nombre=nombre).first()
            if existe is not None and existe.pk != self.instance.pk:
                self.add_error('nombre', 'Ya existe otra intervención con ese nombre.')

        if descripcion and len(descripcion) < 100:
            self.add_error('descripcion', 'La descripción debe tener al menos 100 caracteres.')

        if nivel_riesgo is not None and not (0 <= nivel_riesgo <= 10):
            self.add_error('nivel_riesgo', 'El nivel de riesgo debe estar entre 0 y 10.')

        if fecha_programada and fecha_recuperacion and fecha_programada >= fecha_recuperacion:
            self.add_error('fecha_programada', 'Debe ser anterior a la fecha de recuperación.')
            self.add_error('fecha_recuperacion', 'Debe ser posterior a la fecha programada.')

        hoy = date.today()
        if fecha_recuperacion and fecha_recuperacion < hoy:
            self.add_error('fecha_recuperacion', 'Debe ser igual o posterior a hoy.')

        fecha_limite = hoy - timedelta(days=180)
        if animales:
            for animal in animales:
                if animal.fecha_nacimiento > fecha_limite:
                    self.add_error('animales', f'El animal {animal.nombre} debe tener más de 6 meses.')
                    break

        return self.cleaned_data


# 3. FORMULARIO PARA ELIMINAR INTERVENCIÓN (Campos deshabilitados)
class IntervencionEliminarForm(forms.ModelForm):
    class Meta:
        model = Intervencion
        fields = [
            'nombre', 'descripcion', 'apto', 'nivel_riesgo',
            'fecha_programada', 'fecha_recuperacion', 'completada', 'veterinario'
        ]
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
            'fecha_programada': forms.DateInput(attrs={'type': 'date'}),
            'fecha_recuperacion': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.disabled = True


# 4. FORMULARIO DE BÚSQUEDA AVANZADA INTERVENCIÓN
class BusquedaAvanzadaIntervencionForm(forms.Form):
    texto = forms.CharField(required=False, label='Nombre o descripción', help_text='Mínimo 3 caracteres')
    apto = forms.MultipleChoiceField(
        choices=Intervencion.OPCIONES_APTO,
        required=False,
        label='Estado apto',
        widget=forms.CheckboxSelectMultiple,
    )
    riesgo_min = forms.IntegerField(required=False, label='Riesgo mínimo')
    riesgo_max = forms.IntegerField(required=False, label='Riesgo máximo')
    fecha_desde = forms.DateField(required=False, label='Fecha desde', widget=forms.DateInput(attrs={'type': 'date'}))
    fecha_hasta = forms.DateField(required=False, label='Fecha hasta', widget=forms.DateInput(attrs={'type': 'date'}))
    animales = forms.ModelMultipleChoiceField(queryset=Animal.objects.all(), required=False, label='Animales')
    no_completadas = forms.BooleanField(required=False, label='Solo no completadas')

    def clean(self):
        super().clean()

        texto = self.cleaned_data.get('texto')
        apto = self.cleaned_data.get('apto')
        riesgo_min = self.cleaned_data.get('riesgo_min')
        riesgo_max = self.cleaned_data.get('riesgo_max')
        fecha_desde = self.cleaned_data.get('fecha_desde')
        fecha_hasta = self.cleaned_data.get('fecha_hasta')
        animales = self.cleaned_data.get('animales')
        no_completadas = self.cleaned_data.get('no_completadas')

        if (not texto and not apto and riesgo_min is None and riesgo_max is None
                and fecha_desde is None and fecha_hasta is None and not animales and not no_completadas):
            self.add_error('texto', 'Introduce al menos un valor para buscar.')

        if texto and len(texto) < 3:
            self.add_error('texto', 'Debes introducir al menos 3 caracteres.')

        if fecha_desde and fecha_hasta and fecha_hasta < fecha_desde:
            self.add_error('fecha_desde', 'La fecha desde no puede ser posterior a la fecha hasta.')
            self.add_error('fecha_hasta', 'La fecha hasta no puede ser anterior a la fecha desde.')

        if riesgo_min is not None and riesgo_max is not None and riesgo_max < riesgo_min:
            self.add_error('riesgo_min', 'El riesgo mínimo no puede ser mayor que el máximo.')
            self.add_error('riesgo_max', 'El riesgo máximo no puede ser menor que el mínimo.')

        return self.cleaned_data


# ==========================================
# MODELO 2: COMENTARIO
# ==========================================

# 1. FORMULARIO SOLO PARA CREAR COMENTARIO
class ComentarioCrearForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['titulo', 'texto', 'puntuacion', 'fecha_comentario', 'aplicacion', 'usuario']
        labels = {
            'titulo': 'Título del comentario',
            'texto': 'Texto (mínimo 100 caracteres)',
            'puntuacion': 'Puntuación',
            'fecha_comentario': 'Fecha del comentario',
            'aplicacion': 'Aplicación móvil',
            'usuario': 'Usuario',
        }
        widgets = {
            'texto': forms.Textarea(attrs={'rows': 4}),
            'fecha_comentario': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        super().clean()

        titulo = self.cleaned_data.get('titulo')
        texto = self.cleaned_data.get('texto')
        fecha_comentario = self.cleaned_data.get('fecha_comentario')
        aplicacion = self.cleaned_data.get('aplicacion')

        if titulo and Comentario.objects.filter(titulo=titulo).exists():
            self.add_error('titulo', 'Ya existe un comentario con ese título.')

        if texto and len(texto) < 100:
            self.add_error('texto', 'El comentario debe tener al menos 100 caracteres.')

        hoy = date.today()
        if fecha_comentario:
            if fecha_comentario > hoy:
                self.add_error('fecha_comentario', 'La fecha no puede ser posterior a hoy.')
            if aplicacion and fecha_comentario <= aplicacion.fecha_lanzamiento:
                self.add_error('fecha_comentario', f'Debe ser posterior al lanzamiento ({aplicacion.fecha_lanzamiento}).')

        return self.cleaned_data


# 2. FORMULARIO SOLO PARA ACTUALIZAR COMENTARIO
class ComentarioActualizarForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['titulo', 'texto', 'puntuacion', 'fecha_comentario', 'aplicacion', 'usuario']
        labels = {
            'titulo': 'Título del comentario',
            'texto': 'Texto (mínimo 100 caracteres)',
            'puntuacion': 'Puntuación',
            'fecha_comentario': 'Fecha del comentario',
            'aplicacion': 'Aplicación móvil',
            'usuario': 'Usuario',
        }
        widgets = {
            'texto': forms.Textarea(attrs={'rows': 4}),
            'fecha_comentario': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        super().clean()

        titulo = self.cleaned_data.get('titulo')
        texto = self.cleaned_data.get('texto')
        fecha_comentario = self.cleaned_data.get('fecha_comentario')
        aplicacion = self.cleaned_data.get('aplicacion')

        if titulo:
            existe = Comentario.objects.filter(titulo=titulo).first()
            if existe is not None and existe.pk != self.instance.pk:
                self.add_error('titulo', 'Ya existe otro comentario con ese título.')

        if texto and len(texto) < 100:
            self.add_error('texto', 'El comentario debe tener al menos 100 caracteres.')

        hoy = date.today()
        if fecha_comentario:
            if fecha_comentario > hoy:
                self.add_error('fecha_comentario', 'La fecha no puede ser posterior a hoy.')
            if aplicacion and fecha_comentario <= aplicacion.fecha_lanzamiento:
                self.add_error('fecha_comentario', f'Debe ser posterior al lanzamiento ({aplicacion.fecha_lanzamiento}).')

        return self.cleaned_data


# 3. FORMULARIO PARA ELIMINAR COMENTARIO (Campos deshabilitados)
class ComentarioEliminarForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['titulo', 'texto', 'puntuacion', 'fecha_comentario', 'aplicacion', 'usuario']
        widgets = {
            'texto': forms.Textarea(attrs={'rows': 3}),
            'fecha_comentario': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.disabled = True


# 4. FORMULARIO DE BÚSQUEDA AVANZADA COMENTARIO
class BusquedaAvanzadaComentarioForm(forms.Form):
    texto = forms.CharField(required=False, label='Título o texto', help_text='Mínimo 3 caracteres')
    puntuaciones = forms.MultipleChoiceField(
        choices=Comentario.PUNTUACIONES,
        required=False,
        label='Puntuaciones',
        widget=forms.CheckboxSelectMultiple,
    )
    fecha_desde = forms.DateField(required=False, label='Fecha desde', widget=forms.DateInput(attrs={'type': 'date'}))
    fecha_hasta = forms.DateField(required=False, label='Fecha hasta', widget=forms.DateInput(attrs={'type': 'date'}))
    aplicaciones = forms.ModelMultipleChoiceField(
        queryset=AplicacionMovil.objects.all(),
        required=False,
        label='Aplicaciones móviles',
    )

    def clean(self):
        super().clean()

        texto = self.cleaned_data.get('texto')
        puntuaciones = self.cleaned_data.get('puntuaciones')
        fecha_desde = self.cleaned_data.get('fecha_desde')
        fecha_hasta = self.cleaned_data.get('fecha_hasta')
        aplicaciones = self.cleaned_data.get('aplicaciones')

        if not texto and not puntuaciones and fecha_desde is None and fecha_hasta is None and not aplicaciones:
            self.add_error('texto', 'Introduce al menos un valor para buscar.')

        if texto and len(texto) < 3:
            self.add_error('texto', 'Debes introducir al menos 3 caracteres.')

        if fecha_desde and fecha_hasta and fecha_hasta < fecha_desde:
            self.add_error('fecha_desde', 'La fecha desde no puede ser posterior a la fecha hasta.')
            self.add_error('fecha_hasta', 'La fecha hasta no puede ser anterior a la fecha desde.')

        return self.cleaned_data