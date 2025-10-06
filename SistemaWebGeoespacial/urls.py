from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('mapa', views.mapa, name='mapa'),
    path('registro', views.pagregistro, name='registro'),
    path('login', auth_views.LoginView.as_view(template_name="login.html"), name='login'),
    path('logout', auth_views.LogoutView.as_view(next_page='mapa'), name='logout'),
    path('get-subcategorias/<int:categoria_id>/', views.get_subcategorias, name='get_subcategorias'),
    ]