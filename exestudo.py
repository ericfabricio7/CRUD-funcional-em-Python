estoque = []

def criar_produto():
    nome=input("Digite o nome do produto: ").upper().strip()
    valor=float(input("Digite o valor do produto: ").strip())
    produto = {
        "nome": nome,
        "valor": valor,
    }
    return produto

def listar_produto():
    for produto in estoque:
        print(produto)

def atualizar_produto():
    nome_produto=input("Qual produto? ").upper().strip()
    encontrado=False
    for produto in estoque:
        if produto["nome"] == nome_produto:
            encontrado=True
            break
    if encontrado==True:
        op=int(input("0-SIM\n1-NÃO\nDeseja substituir o nome do produto? "))
        if op==0:
            nome_final=input("Qual seria o novo nome? ").upper().strip()
        else:
            nome_final=nome_produto
        novo_preco=float(input("Qual seria o novo preço? ").strip())
        produto["nome"]=nome_final
        produto["valor"]=novo_preco
    else:
        print("Inválido")

def deletar_produto():
    nome_produto=input("Qual produto? ").upper().strip()
    encontrado=False
    for produto in estoque:
        if produto["nome"] == nome_produto:
            estoque.remove(produto)
            encontrado=True
            break
    if not encontrado:
        print("Inválido")

def valor_total():
    valor=sum(produto["valor"] for produto in estoque)
    print(f"O valor total que tem no estoque é: {valor}R$")
    
    

while True:
    opcao=int(input("\n1 - Cadastrar produto\n" \
    "2 - Listar produtos\n3 - Atualizar produto\n" \
    "4 - Remover produto\n5 - Valor total do estoque\n" \
    "0 - Sair\nEscolha: ").strip())
    
    match opcao:
        case 1:
            novo_produto=criar_produto()
            estoque.append(novo_produto)
        case 2:
            listar_produto()
        case 3:
            atualizar_produto()
        case 4:
            deletar_produto()
        case 5:
            valor_total()
        case 0:
            break
        case _:
            print("Inválido")
