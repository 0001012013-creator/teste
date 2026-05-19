from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth import get_user_model

User = get_user_model()

# ──────────────────────────────────────────────
# Mapeamento de perfis (roles) → rotas de destino
# ──────────────────────────────────────────────
ROLE_REDIRECT = {
    "aluno": "/aluno/",
    "professor": "/professor/",
    "admin": "/admin/",
}

DEFAULT_REDIRECT = "/"  # fallback caso o perfil não seja reconhecido


def get_user_role(user):
    """
    Retorna o papel (role) do usuário.
    Adapte esta função ao seu modelo de usuário:
      - Se usar um campo `role` no modelo customizado → user.role
      - Se usar groups do Django → user.groups.first().name
      - Se usar is_staff / is_superuser → lógica abaixo
    """
    if hasattr(user, "role"):          # campo `role` no modelo customizado
        return user.role

    if user.is_superuser or user.is_staff:
        return "admin"

    # Fallback: verifica groups
    group = user.groups.first()
    if group:
        return group.name.lower()

    return None                        # role desconhecida


# ──────────────────────────────────────────────
# View principal de login
# ──────────────────────────────────────────────
@never_cache
@require_http_methods(["GET", "POST"])
def login_view(request):
    """Exibe e processa o formulário de login."""

    # Usuário já autenticado → redireciona para o dashboard correto
    if request.user.is_authenticated:
        return _redirect_by_role(request.user)

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        # ── Validação básica de campos ──
        if not email or not password:
            messages.error(request, "Informe o e-mail e a senha.")
            return render(request, "accounts/login.html", {"email": email})

        # ── Tenta autenticar ──
        # O backend padrão do Django usa `username`; se usar e-mail como
        # username, passe `username=email`. Se tiver backend customizado
        # que aceita `email=`, use conforme configurado no settings.
        user = authenticate(request, username=email, password=password)

        if user is None:
            messages.error(request, "E-mail ou senha inválidos.")
            return render(request, "accounts/login.html", {"email": email})

        if not user.is_active:
            messages.error(request, "Sua conta está desativada. Entre em contato com o suporte.")
            return render(request, "accounts/login.html", {"email": email})

        # ── Login bem-sucedido ──
        login(request, user)
        return _redirect_by_role(user)

    return render(request, "accounts/login.html")


def _redirect_by_role(user):
    """Retorna um HttpResponseRedirect baseado no perfil do usuário."""
    role = get_user_role(user)
    url = ROLE_REDIRECT.get(role, DEFAULT_REDIRECT)
    return redirect(url)


# ──────────────────────────────────────────────
# Logout
# ──────────────────────────────────────────────
@login_required
def logout_view(request):
    """Encerra a sessão e redireciona para o login."""
    logout(request)
    messages.success(request, "Você saiu da conta com sucesso.")
    return redirect("accounts:login")


# ──────────────────────────────────────────────
# Esqueci minha senha (endpoint + formulário)
# ──────────────────────────────────────────────
@never_cache
@require_http_methods(["GET", "POST"])
def forgot_password_view(request):
    """
    Exibe o formulário de redefinição de senha.
    Usa o PasswordResetForm nativo do Django, que envia
    o e-mail de redefinição automaticamente.
    """
    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            form.save(
                request=request,
                use_https=request.is_secure(),
                email_template_name="registration/password_reset_email.html",
                subject_template_name="registration/password_reset_subject.txt",
            )
            messages.success(
                request,
                "Se esse e-mail estiver cadastrado, você receberá as instruções em breve.",
            )
            return redirect("accounts:login")
        # Se inválido, re-renderiza com erros
    else:
        form = PasswordResetForm()

    return render(request, "accounts/forgot_password.html", {"form": form})


# ──────────────────────────────────────────────
# Dashboards protegidos por perfil
# ──────────────────────────────────────────────
@login_required
def aluno_dashboard(request):
    if get_user_role(request.user) != "aluno":
        messages.error(request, "Acesso negado.")
        return redirect("accounts:login")
    return render(request, "aluno/dashboard.html")


@login_required
def professor_dashboard(request):
    if get_user_role(request.user) != "professor":
        messages.error(request, "Acesso negado.")
        return redirect("accounts:login")
    return render(request, "professor/dashboard.html")


@login_required
def admin_dashboard(request):
    if get_user_role(request.user) != "admin":
        messages.error(request, "Acesso negado.")
        return redirect("accounts:login")
    return render(request, "admin_panel/dashboard.html")