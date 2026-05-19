"""
decorators.py  –  atalhos para proteger views por perfil (role).

Uso:
    from accounts.decorators import role_required

    @role_required("professor")
    def minha_view(request): ...

    # Múltiplos roles permitidos:
    @role_required("admin", "professor")
    def outra_view(request): ...
"""

from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .views import get_user_role


def role_required(*roles):
    """
    Garante que o usuário esteja autenticado E possua um dos roles informados.
    Caso contrário, redireciona para /login/ com mensagem de erro.
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required(login_url="/login/")
        def _wrapped(request, *args, **kwargs):
            if get_user_role(request.user) in roles:
                return view_func(request, *args, **kwargs)
            messages.error(request, "Você não tem permissão para acessar esta página.")
            return redirect("accounts:login")
        return _wrapped
    return decorator