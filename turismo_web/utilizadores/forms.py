from django import forms 
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Perfil

class FormularioRegisto(forms.Form):

    username = forms.CharField(
        label='Nome de utilizador',
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    tipo = forms.ChoiceField(
        label='Tipo de Conta',
        choices=[
            ('turista',  'Turista / Visitante'),
            ('operador', 'Operador Turístico'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    password2 = forms.CharField(
        label='Confirmar Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Este username já existe. Por favor escolha outro.")
        return username
    
    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password1')
        p2 = cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("As passwords não coincidem.")
        return cleaned_data
    
    def save(self):
        dados = self.cleaned_data

        user = User.objects.create_user(
            username=dados['username'],
            email = dados['email'],
            password=dados['password1'],
        )

        Perfil.objects.create(user=user, tipo=dados['tipo'])
        return user
    
class FormularioLogin(AuthenticationForm):
    username = forms.CharField(
        label='Nome de utilizador',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

class FormularioDestino (forms.Form):

    nome = forms.CharField(
        label= 'Nome do Destino',
        max_length=200,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'ex: Ilha de Moçambique'
        })
    )

    foto = forms.ImageField(
    label='Foto',
    required=False,  # opcional
    widget=forms.FileInput(attrs={'class': 'form-control'})
    )

    descricao = forms.CharField(
        label='Descrição',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Descreve o destino...'
        })
    )

    localizacao = forms.CharField(
        label='Localização',
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ex: Nampula, Moçambique'
        })
    )

    categoria = forms.ChoiceField(
        label='Categoria',
        choices=[
            ('praia',       'Praia'),
            ('parque',      'Parque Nacional'),
            ('cultura',     'Cultura e Património'),
            ('hotel',       'Hotel / Alojamento'),
            ('restaurante', 'Restaurante'),
        ],
        widget=forms.Select(attrs={'class': 'form-select'})
    )

class FormularioFeedback(forms.Form):

    comentario = forms.CharField(
        label='Comentário',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Partilha a tua experiência...'
        })
    )

    rating = forms.ChoiceField(
        label='Avaliação',
        choices=[
            (1, '⭐ — Mau'),
            (2, '⭐⭐ — Razoável'),
            (3, '⭐⭐⭐ — Bom'),
            (4, '⭐⭐⭐⭐ — Muito Bom'),
            (5, '⭐⭐⭐⭐⭐ — Excelente'),
        ],
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
    )