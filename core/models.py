from django.db import models


class Usuario(models.Model):

    TIPOS_USUARIO = (
        ('aluno', 'Aluno'),
        ('professor', 'Professor'),
        ('admin', 'Administrador'),
    )

    nome = models.CharField(max_length=150)

    email = models.EmailField(unique=True)

    senha = models.CharField(max_length=255)

    tipo_usuario = models.CharField(
        max_length=20,
        choices=TIPOS_USUARIO
    )

    foto_perfil = models.ImageField(
        upload_to='perfil/',
        blank=True,
        null=True
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
