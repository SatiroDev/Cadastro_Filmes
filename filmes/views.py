from django.shortcuts import render


filmes_cadastrados = []

# Create your views here.

def index(request):
    if request.method == 'POST':
        nome_filme = request.POST.get('filme')
        genero_filme = request.POST.get('genero')
        lancamento = request.POST.get('lancamento')
        descricao = request.POST.get('descricao')

        filmes_cadastrados.append({
            'nome_filme': nome_filme,
            'genero': genero_filme,
            'lancamento': lancamento,
            'descricao': descricao
        })
    return render(request, 'cadastro/cadastro.html')

def tela_listagem(request):
    return render(request, 'listagem/listagem.html', context={'filmes': filmes_cadastrados})