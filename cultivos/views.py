from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import CultivoForm


@require_http_methods(['GET', 'HEAD', 'POST'])
def registro(request):
    if request.user.is_authenticated:
        return redirect('cultivos:lista')

    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        usuario = form.save()
        login(request, usuario)
        return redirect('cultivos:lista')

    return render(request, 'registration/registro.html', {'form': form})


def inicio(request):
    return render(request, 'cultivos/inicio.html')


@login_required
def lista(request):
    return render(
        request, 'cultivos/lista.html', {'cultivos': request.user.cultivos.all()}
    )


@login_required
@require_http_methods(['GET', 'HEAD', 'POST'])
def crear(request):
    form = CultivoForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        cultivo = form.save(commit=False)
        cultivo.propietario = request.user
        cultivo.save()
        return redirect('cultivos:detalle', pk=cultivo.pk)

    return render(request, 'cultivos/crear.html', {'form': form})


@login_required
def detalle(request, pk):
    cultivo = get_object_or_404(request.user.cultivos.all(), pk=pk)
    return render(request, 'cultivos/detalle.html', {'cultivo': cultivo})
