from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("admin-matriculas/", views.admin_matriculas, name="admin_matriculas"),
    path("admin/", views.admin, name="admin"),
    path("cursos/", views.cursos, name="cursos"),
    path("login/", views.login, name="login"),
    path("matricula-finalizacao/", views.matricula_finalizacao, name="matricula_finalizacao"),
    path("matricula-p2/", views.matricula_p2, name="matricula_p2"),
    path("matricula/", views.matricula, name="matricula"),
    path("recuperarsenha/", views.recuperarsenha, name="recuperarsenha"),
    path("sobrenos/", views.sobrenos, name="sobrenos")
]