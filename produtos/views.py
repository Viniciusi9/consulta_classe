import csv
import json
from pathlib import Path
from django.shortcuts import render

ARQUIVO_PRODUTOS = Path(__file__).resolve().parent / "produtos.csv"

def carregar_produtos():
    with ARQUIVO_PRODUTOS.open(encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))

def buscar_produto(produtos, termo):
    termo = termo.strip().lower()
    if not termo:
        return None
    for produto in produtos:
        if termo.isdigit():
            if termo == produto["cpd"].strip().lower():
                return produto
        elif termo in produto["nome"].lower():
            return produto
    return None

PRODUTOS_CADASTRADOS = carregar_produtos()

def consulta_produtos(request):
    termo_busca = request.GET.get('busca', '').strip()
    produto_encontrado = None
    erro = None

    if termo_busca:
        produto_encontrado = buscar_produto(PRODUTOS_CADASTRADOS, termo_busca)
        if not produto_encontrado:
            erro = "Produto não encontrado."

    contexto = {
        'produto': produto_encontrado,
        'erro': erro,
        'termo_busca': termo_busca,
        # Converte a lista de produtos para texto JSON para o JavaScript ler na tela
        'produtos_json': json.dumps(PRODUTOS_CADASTRADOS)
    }
    return render(request, 'produtos/consulta.html', contexto)
