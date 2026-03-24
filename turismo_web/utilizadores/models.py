from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):

     TIPOS = [
         ('turista', 'Turista'),
         ('operador', 'Operador Turístico'),
     ]
     user = models.OneToOneField(User, on_delete=models.CASCADE)
     tipo = models.CharField(max_length=20, choices=TIPOS, default='turista')

     def __str__(self):
         return f"{self.user.username} - {self.tipo}"


class Destino(models.Model):

   CATEGORIAS = [
       ('praia',       'Praia'),
       ('parque',      'Parque Nacional'),
       ('cultura',     'Destino Cultural'),
       ('hotel',       'Hotel'),
       ('restaurante', 'Restaurante'),
   ]

   operador = models.ForeignKey(
       User,
       on_delete=models.CASCADE,
       related_name='destinos'
   )
   nome       =models.CharField(max_length=100)
   descricao  =models.TextField()
   localizacao=models.CharField(max_length=200)
   categoria  =models.CharField(max_length=20, choices=CATEGORIAS)
   foto       =models.ImageField(upload_to='destinos/', blank=True, null=True)
   criado_em  =models.DateTimeField(auto_now_add=True)
   
   def __str__(self):
       return self.nome

class Feedback(models.Model):
    RATINGS = [
        (1, '⭐'),
        (2, '⭐⭐'),
        (3, '⭐⭐⭐'),
        (4, '⭐⭐⭐⭐'),
        (5, '⭐⭐⭐⭐⭐'),
    ]

    destino    = models.ForeignKey(Destino, on_delete=models.CASCADE, related_name='feedbacks')
    turista    = models.ForeignKey(User, on_delete=models.CASCADE)
    comentario = models.TextField()
    rating     = models.IntegerField(choices=RATINGS)
    criado_em  = models.DateTimeField(auto_now_add=True)

class Meta:
    unique_together = ('destino', 'turista') 

def __str__(self):
    return f"{self.turista.username} - {self.destino.nome} ({self.rating}⭐)"
