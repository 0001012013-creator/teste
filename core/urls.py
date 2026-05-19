from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "accounts"

urlpatterns = [
    # ── Login / Logout ──
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # ── Esqueci minha senha (passo 1 – solicitar e-mail) ──
    path("esqueci-minha-senha/", views.forgot_password_view, name="forgot_password"),

    # ── Redefinir senha (passos 2-4 – fluxo nativo do Django) ──
    path(
        "redefinir-senha/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset_confirm.html",
            success_url="/login/",
        ),
        name="password_reset_confirm",
    ),

    # ── Dashboards por perfil ──
    path("aluno/", views.aluno_dashboard, name="aluno_dashboard"),
    path("professor/", views.professor_dashboard, name="professor_dashboard"),
    path("admin-painel/", views.admin_dashboard, name="admin_dashboard"),
]