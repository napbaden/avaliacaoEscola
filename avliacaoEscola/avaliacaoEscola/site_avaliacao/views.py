from django.shortcuts import render
from django.http import HttpResponse
from .models import Nota
import time

def index(request):
    return render(request, "index.html")

def avaliacao_view(request):
    if request.method == "POST":
        nota = request.POST.get("avaliacao")  # captura a nota escolhida (1 a 10)

        if nota:  # se o usuário marcou uma opção   # Aqui você pode salvar no banco, registrar log, etc.   # Exemplo: salvar em um modelo  # Avaliacao.objects.create(nota=int(nota))
            Nota.objects.create(nota=int(nota))

            return index(request)
            
            
        else:
            return HttpResponse("Você não escolheu nenhuma nota!")

    # Se for GET, apenas renderiza o template com o formulário
    return render(request, "avaliacao.html")