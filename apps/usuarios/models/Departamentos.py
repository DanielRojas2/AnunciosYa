from django.db import models

class Departamentos(models.Model):
    departamento = models.CharField(max_length=10, unique=True)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Departamento'
        verbose_name_plural = 'Departamentos'
        ordering = ['departamento']
        indexes = [
            models.Index(fields=['departamento'])
        ]
    
    def __str__(self):
        return f"Departamento: {self.departamento}"
