from django.contrib import admin

from .models import (
    Usuario,
    Turma,
    Disciplina,
    Atividade,
    Resposta,
    ArquivoResposta,
    PerguntaIA,
    Mensagem,
    SolicitacaoSenha,
    Frequencia,
    AlunoTurma
)

admin.site.register(Usuario)
admin.site.register(Turma)
admin.site.register(Disciplina)
admin.site.register(Atividade)
admin.site.register(Resposta)
admin.site.register(ArquivoResposta)
admin.site.register(PerguntaIA)
admin.site.register(Mensagem)
admin.site.register(SolicitacaoSenha)
admin.site.register(Frequencia)
admin.site.register(AlunoTurma)

# Register your models here.
