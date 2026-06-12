def hello():
    """Função de exemplo"""
    return 'Hello from agente!'

def processar_dados(dados):
    """Processa uma lista de dados"""
    return [x * 2 for x in dados]

if __name__ == '__main__':
    print(hello())
    print(f"Dados: {processar_dados([1, 2, 3, 4])}")
