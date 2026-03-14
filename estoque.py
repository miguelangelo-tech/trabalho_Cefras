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