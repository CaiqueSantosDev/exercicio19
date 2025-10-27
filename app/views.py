from django.http import HttpResponseRedirect, HttpResponseBadRequest

def site(request, dominio):
    # Redireciona para o domínio capturado
    if dominio.endswith(('.com', '.org')):
        return HttpResponseRedirect(f"https://{dominio}")
    else:
        return HttpResponseBadRequest("Domínio inválido")
