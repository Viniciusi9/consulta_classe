from django.contrib import admin
from django.urls import path
from produtos.views import consulta_produtos

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', consulta_produtos, name='home'), # Carrega a consulta direto na página inicial
]
