#=================================================
# Exercício 1 - Classe Produto (atributos e método)
#=================================================

class Produto:
    def __init__(self, nome, preço, estoque):
        self.nome = nome 
        self.preço = preço
        self.estoque = estoque

    def exibir_info(self):
        print(f"{self.nome}: R${self.preço} | {self.estoque} und.")

#intanciando produtos==============================
café = Produto("Café", 18.90, 50)
pedido = Pedido()        

class Pedido:
    def __init__(self):
        self.itens =[]

    def adicionar_produtos (self, produto:Produto):
        self.itens.append(produto.nome)
        print(f"Adicionado: {produto.nome}")


#Criando os dois objetos================================
café = Produto("Café", 18.90, 50)
pedido = Pedido()        
café.exibir()
# Interação : pedido recebe café 
pedido.adicionar_produtos(café)