from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('dashboard/operador/', views.dashboard_operador, name='dashboard_operador'),
    path('dashboard/turista/', views.dashboard_turista, name='dashboard_turista'),
    path('logout/', views.logout_view, name='logout'),
    path('destino_form/', views.criar_destino_view, name='criar_destino'),
    path('meus_destinos/', views.meus_destinos, name='meus_destinos'),
    path('destino/editar/<int:id>/', views.editar_destino, name='editar_destino'),
    path('destino/apagar/<int:id>/', views.apagar_destino, name='apagar_destino'),
    path('destinos/', views.lista_destinos, name='lista_destinos'),
    path('destinos/<int:id>/', views.detalhe_destino, name='detalhe_destino'),
]
