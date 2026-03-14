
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