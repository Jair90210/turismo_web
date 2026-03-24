from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import FormularioRegisto, FormularioLogin, FormularioDestino
from .models import Perfil, Destino
from django.contrib.auth import authenticate, login, logout
from .forms import FormularioLogin
from .models import Perfil, Destino, Feedback
from .forms import FormularioRegisto, FormularioLogin, FormularioDestino, FormularioFeedback

def signup_view(request):

    if request.method == 'POST':
        form = FormularioRegisto(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard/')
    else:
        form = FormularioRegisto()

    return render(request, 'utilizadores/signup.html', {'form':form})


def login_view(request):
    if request.method == 'POST':
        form = FormularioLogin(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/dashboard/')
        
    
    else:
        form = FormularioLogin(request)
    
    return render(request, 'utilizadores/login.html', {'form':form})

@login_required
def dashboard_view(request):
 if request.user.perfil.tipo == 'operador':
        return redirect('dashboard_operador')
 else:
        return redirect('dashboard_turista')
 
@login_required
def dashboard_operador(request):
    if request.user.perfil.tipo != 'operador':
        return redirect('dashboard_turista')
    
    total_destinos = Destino.objects.filter(operador=request.user).count()

    return render(request, 'utilizadores/dashboard_operador.html', {
        'total_destinos': total_destinos
    })

@login_required
def dashboard_turista(request):
    if request.user.perfil.tipo != 'turista':
        return redirect('dashboard_operador')
    
    destinos_recentes = Destino.objects.all().order_by('-criado_em')[:6]

    return render(request, 'utilizadores/dashboard_turista.html', {
        'destinos_recentes': destinos_recentes      
    })

def logout_view(request):
    logout(request)
    return redirect('/login/')

@login_required
def criar_destino_view(request):

    if request.user.perfil.tipo != 'operador':
        return redirect('/dashboard/')
    
    if request.method == 'POST':
        form = FormularioDestino(request.POST)

        if form.is_valid():
            dados = form.cleaned_data
            Destino.objects.create(
                operador=request.user,
                nome=dados['nome'],
                descricao=dados['descricao'],
                localizacao=dados['localizacao'],
                categoria=dados['categoria'],
                foto=dados.get('foto')
            )
            return redirect('meus_destinos')
    else:
        form = FormularioDestino()
    return render(request, 'destinos/destino_form.html', {'form': form})

@login_required
def meus_destinos(request):

    if request.user.perfil.tipo != 'operador':
        return redirect('dashboard')
    
    destinos = Destino.objects.filter(operador=request.user)

    return render(request, 'destinos/meus_destinos.html', {
        'destinos': destinos})


@login_required
def editar_destino(request, id):

    destino = Destino.objects.get(id=id, operador=request.user)

    if request.method == 'POST':
        form = FormularioDestino(request.POST, request.FILES)

        if form.is_valid():
            dados = form.cleaned_data
            destino.nome = dados['nome']
            destino.descricao = dados['descricao']
            destino.localizacao = dados['localizacao']
            destino.categoria = dados['categoria']
            if dados.get('foto'):
                destino.foto = dados['foto']
            destino.save()
            return redirect('meus_destinos')
    else:
        form = FormularioDestino(initial={
            'nome':      destino.nome,
            'descricao': destino.descricao,
            'localizacao': destino.localizacao,
            'categoria': destino.categoria,
        })
    return render(request, 'destinos/destino_form.html', {
        'form': form,
        'destino': destino,
        
    })

@login_required
def apagar_destino(request, id):

    destino = Destino.objects.get(id=id, operador=request.user)
    destino.delete()
    return redirect('meus_destinos')

def lista_destinos(request):
    destinos = Destino.objects.all()

    return render(request, 'destinos/lista_destinos.html', {
        'destinos': destinos
    })




def detalhe_destino(request, id):

    destino   = Destino.objects.get(id=id)
    feedbacks = destino.feedbacks.all().order_by('-criado_em')

    # calcula a média do rating
    total    = feedbacks.count()
    media    = round(sum(f.rating for f in feedbacks) / total, 1) if total > 0 else None

    # verifica se o turista já deixou feedback
    ja_avaliou = False
    if request.user.is_authenticated:
        ja_avaliou = Feedback.objects.filter(destino=destino, turista=request.user).exists()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        if request.user.perfil.tipo != 'turista':
            return redirect('detalhe_destino', id=id)

        if ja_avaliou:
            return redirect('detalhe_destino', id=id)

        form = FormularioFeedback(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            Feedback.objects.create(
                destino=destino,
                turista=request.user,
                comentario=dados['comentario'],
                rating=dados['rating'],
            )
            return redirect('detalhe_destino', id=id)
    else:
        form = FormularioFeedback()

    return render(request, 'destinos/detalhe_destino.html', {
        'destino':    destino,
        'feedbacks':  feedbacks,
        'form':       form,
        'media':      media,
        'total':      total,
        'ja_avaliou': ja_avaliou,
    })
# Create your views here.

