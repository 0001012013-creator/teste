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

class Turma(models.Model):

    nome = models.CharField(max_length=100)

    descricao = models.TextField(
        blank=True,
        null=True
    )

    ano_letivo = models.IntegerField()

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
    
class Disciplina(models.Model):

    nome = models.CharField(max_length=100)

    descricao = models.TextField(
        blank=True,
        null=True
    )

    turma = models.ForeignKey(
        Turma,
        on_delete=models.CASCADE
    )

    professor = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'professor'}
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Atividade(models.Model):

    titulo = models.CharField(max_length=150)

    descricao = models.TextField()

    prazo = models.DateTimeField()

    criado_em = models.DateTimeField(auto_now_add=True)

    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.CASCADE
    )

    professor = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'professor'}
    )

    def __str__(self):
        return self.titulo

class Resposta(models.Model):

    STATUS_RESPOSTA = (
        ('pendente', 'Pendente'),
        ('enviado', 'Enviado'),
        ('corrigido', 'Corrigido'),
    )

    atividade = models.ForeignKey(
        Atividade,
        on_delete=models.CASCADE
    )

    aluno = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'aluno'}
    )

    texto_resposta = models.TextField(
        blank=True,
        null=True
    )

    resumo_ia = models.TextField(
        blank=True,
        null=True
    )

    feedback = models.TextField(
        blank=True,
        null=True
    )

    nota = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_RESPOSTA,
        default='pendente'
    )

    enviado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.aluno.nome} - {self.atividade.titulo}'
    corrigido_em = models.DateTimeField(
    blank=True,
    null=True
)

class ArquivoResposta(models.Model):

    resposta = models.ForeignKey(
        Resposta,
        on_delete=models.CASCADE
    )

    arquivo = models.FileField(
        upload_to='respostas/'
    )

    tipo_arquivo = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    enviado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.arquivo.name
    
class Mensagem(models.Model):

    remetente = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='mensagens_enviadas'
    )

    destinatario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='mensagens_recebidas'
    )

    mensagem = models.TextField()

    lida = models.BooleanField(default=False)

    enviada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.remetente.nome} -> {self.destinatario.nome}'
    
class SolicitacaoSenha(models.Model):

    STATUS_SOLICITACAO = (
        ('pendente', 'Pendente'),
        ('finalizado', 'Finalizado'),
    )

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE
    )

    mensagem = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_SOLICITACAO,
        default='pendente'
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.usuario.nome} - {self.status}'


class Frequencia(models.Model):

    aluno = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'aluno'}
    )

    disciplina = models.ForeignKey(
        Disciplina,
        on_delete=models.CASCADE
    )

    presente = models.BooleanField(default=False)

    data_registro = models.DateField()

    def __str__(self):
        return f'{self.aluno.nome} - {self.disciplina.nome}'
    
class AlunoTurma(models.Model):

    aluno = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'aluno'}
    )

    turma = models.ForeignKey(
        Turma,
        on_delete=models.CASCADE
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.aluno.nome} - {self.turma.nome}'

class PerguntaIA(models.Model):

    aluno = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={'tipo_usuario': 'aluno'}
    )

    pergunta = models.TextField()

    resposta = models.TextField()

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Pergunta de {self.aluno.nome}'