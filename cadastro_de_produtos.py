# SOBRE A APLICAÇÃO
# Desenvolva um CRUD de produtos utilizando while no menu e 
# for para listar ou buscar produtos
# Apenas serão permitidos os métodos de lista 
# append (adicionar) e pop (remover a partir de um índice)
# A aplicação deve ser executada até que o valor da opção seja 0
# Caso o valor da opção não exista, informar ao usuário


# DADOS
# O produto deve ter os dados Nome (string) e Preço (float)


# FUNCIONALIDADES
# O sistema deve ter as funções:

# 1 - listarProdutos: Retorna todos os produtos cadastrados 
#       > Dados de entrada: nenhum
#       > Leia todos os produtos
#       > Retorno: lista de produtos

# 2 - adicionarProduto: 
#       > Dados de entrada: dict Produto(nome, preco)
#       > Adiciona um produto (use append)
#       > Retorno: True ou False

# 3 - buscarProduto: 
#       > Dados de entrada: nome do produto (string)
#       > Retorne o índice do produto encontrado, ou None se não for encontrado nenhum item
#       > Retorno: o índice do produto

# 4 - atualizarProduto: Atualiza os dados de um produto
#       > Dados de entrada: índice (int), dict do novo Produto(nome, preco)
#       > Atualiza os dados de um produto já existente
#       > Retorno: True ou False

# 5 - removerProduto: Dado o índice do produto, ele deve ser removido da lista 
#       > Dados de entrada: índice (int)
#       > Remove o produto do índice
#       > Retorno: True ou False

# IMPORTANTE: Ignore os erros de execução. Em funções como atualizar e remover, apenas passe como
# parâmetros índices de produtos existentes.

produtos = [] #Exemplo de item {nome: Arroz, preco: 30.00}

# minha função para listar todos os produtos
def listarProdutos():
    if(len(produtos) == 0): # se eu não tiver nada na lista
        print('Não tem produtos cadastrados')
    else:
        for i in range(len(produtos)):# estou percorrendo a lista 
            p = produtos[i]  
            print(f"{i} - {p['nome']} ... R$ {p['preco']:.2f}")
        
# adicionar meu produto        
def adicionarProduto(produto):
    produtos.append(produto)
    return True  # vou retornar True só pra indicar que deu certo

# buscar produto pelo nome
def buscarProduto(produtoNome):
    for i in range(len(produtos)): # comparo o nome digitado com o nome do produto
        if produtos[i]['nome'] == produtoNome:
            return i 
    return None  # se não achar nada

# atualizar um produto
def atualizarProduto(indice, produto):
    produtos[indice] = produto
    return True 

# remover um produto
def removerProduto(indice):
    produtos.pop(indice)
    return True 

opcao = None
while(opcao != '0'):
    print()
    print('========================================')
    print('               MENU')
    print('========================================')
    print('1 - Listar Produtos')
    print('2 - Adicionar Produto')
    print('3 - Buscar Produto')
    print('4 - Atualizar Produto')
    print('5 - Remover Produto')
    print('0 - Sair')
    print('========================================')
    
    opcao = input('Opção desejada: ')

    if(opcao == '1'): 
        print()
        print('LISTA DE PRODUTOS ======================')
        listarProdutos()
    
    elif(opcao == '2'): 
        print()
        print('ADICIONAR DE PRODUTOS ==================')
        nome = input('Nome:')
        preco = float(input('Preço:'))
        adicionarProduto({'nome': nome, 'preco': preco})
        print('Produto adicionado com sucesso!')
        print('LISTA DE PRODUTOS ======================')
        listarProdutos()
    
    elif(opcao == '3'): 
        print('BUSCAR PRODUTO =========================')
        nome = input('Nome do produto: ')
        indice = buscarProduto(nome)
        if indice is not None:
            print(f"Produto encontrado: {indice}")
        else:
            print("Produto não encontrado")
    
    elif(opcao == '4'): 
        print('ATUALIZAR PRODUTO ======================')
        nome = input('Nome do produto: ')
        indice = buscarProduto(nome)

        if indice is not None:
            novo_nome = input('Novo nome: ')
            novo_preco = float(input('Novo preço: '))
            atualizarProduto(indice, {'nome': novo_nome, 'preco': novo_preco})
            print('Produto atualizado com sucesso!')
        else:
            print('Produto não encontrado')
    
    elif(opcao == '5'): 
        print('REMOVER PRODUTO ========================')
        nome = input('Nome do produto: ')
        indice = buscarProduto(nome)

        if indice is not None:
            removerProduto(indice)
            print('Produto removido com sucesso!')
        else:
            print('Produto não encontrado')
    
    elif(opcao != '0'): 
        print('Opção não existe')    