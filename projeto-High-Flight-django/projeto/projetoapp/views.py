from django.shortcuts import render

# Create your views here.
def admin_matriculas(request):
    return render(request, "admin-matriculas.html")

def index(request):
    return render(request, "index.html")

def admin(request):
    return render(request, "admin.html")

def cursos(request):
    return render(request, "cursos.html")

def login(request):
    return render(request, "login.html")

def matricula_finalizacao(request):
    return render(request, "matricula-finalizacao.html")

def matricula_p2(request):
    return render(request, "matricula-p2.html")

def matricula(request):
    return render(request, "matricula.html")

def recuperarsenha(request):
    return render(request, "recuperarsenha.html")

def sobrenos(request):
    return render(request, "sobrenos.html")




#def todos(request):
#    items = TodoItem.objects.all()
#    return render(request, "todos.html", {"todos": items})