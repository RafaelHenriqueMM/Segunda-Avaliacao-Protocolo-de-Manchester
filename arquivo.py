from collections import deque

cores_manchester = {
    "Vermelho": "Emergência 🔴",
    "Laranja": "Muito urgente 🟠",
    "Amarelo": "Urgente 🟡",
    "Verde": "Pouco urgente 🟢",
    "Azul": "Não urgente 🔵"
}

class NodoArvore:
    def __init__(self, pergunta=None, sim=None, nao=None, cor=None):
        self.pergunta = pergunta
        self.sim = sim
        self.nao = nao
        self.cor = cor

class Fila:
    def __init__(self):
        self.pacientes = deque()
        
    def enqueue(self, paciente):
        self.pacientes.append(paciente)
        
    def dequeue(self):
        if self.pacientes:
            return self.pacientes.popleft()
        return None
    
    def tamanho(self):
        return len(self.pacientes)

def montar_arvore():
    
    nodo_leves = NodoArvore("Apresenta sintomas leves (ex: resfriado)?")
    nodo_leves.sim = NodoArvore(cor="Verde")
    nodo_leves.nao = NodoArvore(cor="Azul")

    nodo_dor = NodoArvore("Está com dor intensa?")
    nodo_dor.sim = NodoArvore(cor="Amarelo")
    nodo_dor.nao = nodo_leves

    nodo_consciente = NodoArvore("Está consciente?")
    nodo_consciente.sim = nodo_dor
    nodo_consciente.nao = NodoArvore(cor="Laranja")

    raiz = NodoArvore("O paciente está respirando?")
    raiz.sim = nodo_consciente
    raiz.nao = NodoArvore(cor="Vermelho")

    return raiz

def triagem(arvore):
    atual = arvore
    while atual.cor is None:
        
        resposta = input(f"{atual.pergunta} (s/n): ").strip().lower()
        
        if resposta == "s":
            atual = atual.sim
            
        elif resposta == "n":
            atual = atual.nao
        
        else:
            print("Resposta inválida. Por favor, digite 's' para sim ou 'n' para não.")
            continue 
            
    return atual.cor

def main():
    arvore = montar_arvore()

    filas = {
        "Vermelho": Fila(),
        "Laranja": Fila(),
        "Amarelo": Fila(),
        "Verde": Fila(),
        "Azul": Fila()
    }

    while True:
        print("\n=== SISTEMA DE TRIAGEM MANCHESTER ===")
        print("1 - Cadastrar paciente")
        print("2 - Chamar paciente")
        print("3 - Mostrar status das filas")
        print("0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do paciente: ")
            cor = triagem(arvore)
            
            classificacao_completa = cores_manchester.get(cor)
            
            print(f"Cor atribuída: {classificacao_completa}")
            filas[cor].enqueue(nome)
            print(f"Paciente {nome} adicionado à fila {cor}.")

        elif opcao == "2":
            ordem = ["Vermelho", "Laranja", "Amarelo", "Verde", "Azul"] 
            chamado = None
            
            for cor in ordem:
                if filas[cor].tamanho() > 0:
                    chamado = filas[cor].dequeue()
                    classificacao_completa = cores_manchester.get(cor)
                    
                    print(f"Chamando paciente da fila '{classificacao_completa}': {chamado}") 
                    break
                    
            if not chamado:
                print("Nenhum paciente na fila.")

        elif opcao == "3":
            print("\n--- Status das Filas ---")
            for cor, fila in filas.items():
                classificacao_completa = cores_manchester.get(cor)
                print(f"Fila {classificacao_completa}: {fila.tamanho()} paciente(s)")

        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()