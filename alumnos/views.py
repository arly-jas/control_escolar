
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q, Count, Avg
from .models import Alumno, Grupo, Calificacion
from .forms import AlumnoForm
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario creado correctamente. Puedes iniciar sesión.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/registro.html', {'form': form})

@login_required
def lista_alumnos(request):
    q = request.GET.get('q', '')
    alumnos = Alumno.objects.filter(
        Q(nombre__icontains=q) | Q(apellidos__icontains=q) | Q(matricula__icontains=q)
    ).order_by('apellidos', 'nombre')
    
    grupos = Grupo.objects.annotate(total=Count('alumno'))
    
    return render(request, 'alumnos/lista.html', {
        'alumnos': alumnos,
        'grupos': grupos,
        'q': q
    })
#Amo a jungwon de enhypen, mi novio, mi esposoooo, mi hombreee, oshiii oshiii y las patatas con queso son ricas 
@login_required
def nuevo_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno registrado exitosamente.')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm()
    return render(request, 'alumnos/form.html', {'form': form})

@login_required
def detalle_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    califs = Calificacion.objects.filter(inscripcion__alumno=alumno)
    promedio = califs.aggregate(p=Avg('valor'))['p']
    
    return render(request, 'alumnos/detalle.html', {
        'alumno': alumno,
        'califs': califs,
        'promedio': promedio
    })

@login_required
def editar_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Datos actualizados')
            return redirect('lista_alumnos')
    else:
        form = AlumnoForm(instance=alumno)
    return render(request, 'alumnos/form.html', {'form': form})



class AlumnoDelete(LoginRequiredMixin, DeleteView):
    model = Alumno
    template_name = 'alumnos/confirmar_baja.html'
    success_url = reverse_lazy('lista_alumnos')

    def form_valid(self, form):
        messages.success(self.request, 'Alumno dado de baja correctamente.')
        return super().form_valid(form)