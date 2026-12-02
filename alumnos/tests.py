from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Grupo, Alumno
 
class AlumnosTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('prueba', password='Prueba.2026')
        self.grupo = Grupo.objects.create(nombre='502', semestre=5)

    def test_lista_pide_sesion(self):
        r = self.client.get(reverse('lista_alumnos'))
        self.assertEqual(r.status_code, 302)
 
    def test_lista_con_sesion(self):
        self.client.login(username='prueba', password='Prueba.2026')
        r = self.client.get(reverse('lista_alumnos'))
        self.assertEqual(r.status_code, 200)

    def datos(self):
        return {'matricula': '99999', 'nombre': 'Ana',
                'apellidos': 'Prueba Uno',
                'fecha_nacimiento': '2009-05-10',
                'grupo': self.grupo.pk}
 
    def test_alta_valida(self):
        self.client.login(username='prueba', password='Prueba.2026')
        self.client.post(reverse('nuevo_alumno'), self.datos())
        self.assertEqual(Alumno.objects.count(), 1)
 
    def test_matricula_repetida(self):
        self.client.login(username='prueba', password='Prueba.2026')
        self.client.post(reverse('nuevo_alumno'), self.datos())
        self.client.post(reverse('nuevo_alumno'), self.datos())
        self.assertEqual(Alumno.objects.count(), 1)
