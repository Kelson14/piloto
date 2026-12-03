from django.shortcuts import render
from django.http import HttpResponse

menu = """
<nav>
    <a href="/">Principal</a> |
    <a href="/sobre/">Sobre</a> |
    <a href="/contato/">Contato</a> |
    <a href="/ajuda/">Ajuda</a> |
    <a href="/item/1/">Exibir Item</a> |
    <a href="/dia_semana/1/">Dia da Semana</a>
</nav>
"""

def index(request):
    return HttpResponse(menu + "<h1>Página Principal</h1>")

def sobre(request):
    return HttpResponse(menu + "<h1>Sobre</h1><p>Informações sobre o sistema.</p>")

def contato(request):
    return HttpResponse(menu + "<h1>Contato</h1><p>Página de contato.</p>")

def ajuda(request):
    return HttpResponse(menu + "<h1>Ajuda</h1><p>Página de ajuda.</p>")

#view exibir_item
def exibir_item(request, id):
    return render(request, "exibir_item.html", {'id': id})

def dia_semana(request, dia):
    #dias da semana
    dias = {
        1: "Segunda-feira",
        2: "Terça-feira",
        3: "Quarta-feira",
        4: "Quinta-feira",
        5: "Sexta-feira",
        6: "Sábado",
        7: "Domingo"
    }
    resultado = dias.get(dia, "Dia inválido")
    return HttpResponse(menu + f"<h1>Dia da Semana</h1><p>O dia passado {dia} corresponde a {resultado}</p>")
