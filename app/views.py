from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def data (request, ano, mes):
    if mes < 1 or mes > 12:
        return HttpResponse("Mês não existe!")
    return HttpResponse(f"Ano : {ano} Mês {mes}")