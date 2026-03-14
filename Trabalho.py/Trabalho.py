

def menu():
    carrinho = 0.0
    
    while True:
        print("\n=== SMART STORE - MENU ===")
        print("1. Cadastrar novo produto")
        print("2. Listar produtos disponíveis")
        print("3. Vender produto (Adicionar ao carrinho)")
        print("4. Fechar compra (Total e Troco)")
        print("5. Desempacotar Kit Promocional")
        print("6. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cod = input("Código: ")
            nome = input("Nome: ")
            preco = input("Preço: ")
            qtd = input("Quantidade: ")
            estoque.cadastrar_produto(cod, nome, preco, qtd)

        elif opcao == '2':
            estoque.listar_produtos()

        elif opcao == '3':
            cod_venda = int(input("Digite o código do produto para o carrinho: "))
            encontrado = False
            for p in estoque.estoque_loja:
                if p['codigo'] == cod_venda:
                    encontrado = True
                    if p['quantidade'] > 0: 
                        carrinho += p['preco']
                        p['quantidade'] -= 1
                        print(f"{p['nome']} adicionado! Total atual: R$ {carrinho:.2f}")
                    else:
                        print("Produto Esgotado") 
            if not encontrado:
                print("Produto não encontrado.")

        elif opcao == '4':
            total_final = vendas.calcular_total_com_desconto(carrinho)
            print(f"\nTotal Bruto: R$ {carrinho:.2f}")
            print(f"Total com Desconto (se aplicável): R$ {total_final:.2f}")
            
            pago = float(input("Valor pago pelo cliente: R$ "))
            if pago >= total_final:
                print(f"Troco: R$ {pago - total_final:.2f}") 
                carrinho = 0.0 # Reseta o carrinho após a venda
            else:
                print("Valor insuficiente!")

        elif opcao == '5':
            kit_gamer = ["Mouse", "Teclado", ["Mousepad", "Cabo RGB", ["Adesivo", "Chaveiro"]]]
            total_itens = vendas.contar_itens_kit(kit_gamer)
            print(f"\nDesempacotando Kit Gamer...")
            print(f"Total de itens encontrados no kit: {total_itens}")

        elif opcao == '6':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()



estoque_loja = []

def cadastrar_produto(codigo, nome, preco, quantidade):
    """Adiciona um novo produto ao estoque[cite: 8, 23]."""
    novo_produto = {
        "codigo": int(codigo),
        "nome": str(nome),
        "preco": float(preco),
        "quantidade": int(quantidade)
    }
    estoque_loja.append(novo_produto)
    print(f"Produto '{nome}' cadastrado com sucesso!")

def listar_produtos():
    """Exibe todos os produtos disponíveis no estoque[cite: 8, 16]."""
    if not estoque_loja:
        print("\nEstoque vazio.")
        return
    
    print("\n--- Produtos em Estoque ---")
    for p in estoque_loja:
        status = "Disponível" if p['quantidade'] > 0 else "ESGOTADO"
        print(f"Cód: {p['codigo']} | {p['nome']} | R$ {p['preco']:.2f} | Qtd: {p['quantidade']} [{status}]")



def calcular_total_com_desconto(total_bruto):
    """Aplica 10% de desconto para compras acima de R$ 100[cite: 25, 26]."""
    if total_bruto > 100.0:
        return total_bruto * 0.90
    return total_bruto

def contar_itens_kit(kit):
    """
    Função Recursiva para contar itens em kits com listas aninhadas[cite: 33, 34].
    """
    total = 0
    for item in kit: 
        if type(item) == str: 
            total += 1
        elif type(item) == list: 
            total += contar_itens_kit(item)
    return total         