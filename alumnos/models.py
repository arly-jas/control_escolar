from django.db import models

class Grupo(models.Model):
    nombre = models.CharField(max_length=10)
    semestre = models.IntegerField()

    class Meta:
        db_table = 'grupo'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return f"{self.nombre} ({self.semestre}° Semestre)"

class Alumno(models.Model):
    grupo = models.ForeignKey(Grupo, on_delete=models.PROTECT)
    matricula = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=80)
    fecha_nacimiento = models.DateField()

    class Meta:
        db_table = 'alumno'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return f"{self.apellidos} {self.nombre}"

class Docente(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'docente'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return self.nombre

class Materia(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'materia'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return self.nombre

class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)

    class Meta:
        db_table = 'inscripcion'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return f"{self.alumno} - {self.materia}"  # Corregido para evitar error de sintaxis

class Calificacion(models.Model):
    inscripcion = models.ForeignKey(Inscripcion, on_delete=models.CASCADE)
    parcial = models.IntegerField()
    valor = models.DecimalField(max_digits=4, decimal_places=2)

    class Meta:
        db_table = 'calificacion'  # Vincula con la tabla exacta de MySQL

    def __str__(self):
        return f"{self.inscripcion} | P{self.parcial}: {self.valor}"