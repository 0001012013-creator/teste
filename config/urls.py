from django.contrib import admin
from django.urls import path, include  # ← adiciona "include" aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls', namespace='accounts')),  # ← adiciona esta linha
]