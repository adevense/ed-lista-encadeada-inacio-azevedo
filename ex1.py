class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

class ListaEncadeada:
    def __init__(self):
        self.inicio = None
        self.quantidade = 0

    def esta_vazia(self):
        return self.inicio is None

    def inserir_no_inicio(self, valor):
        novo_no = No(valor)
        novo_no.proximo = self.inicio
        self.inicio = novo_no
        self.quantidade += 1

    def inserir_no_fim(self, valor):
        novo_no = No(valor)
        if self.esta_vazia():
            self.inicio = novo_no
        else:
            atual = self.inicio
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no
        self.quantidade += 1

    def buscar(self, valor):
        atual = self.inicio
        while atual:
            if atual.valor == valor:
                return True
            atual = atual.proximo
        return False

    def remover(self, valor):
        if self.esta_vazia():
            return False

        if self.inicio.valor == valor:
            self.inicio = self.inicio.proximo
            self.quantidade -= 1
            return True

        atual = self.inicio
        while atual.proximo:
            if atual.proximo.valor == valor:
                atual.proximo = atual.proximo.proximo
                self.quantidade -= 1
                return True
            atual = atual.proximo
        
        return False

    def mostrar_lista(self):
        atual = self.inicio
        while atual:
            print(f"{atual.valor} -> ", end="")
            atual = atual.proximo
        print("Vazio")