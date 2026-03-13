//=================================================
// Exercício 1 - Classe Produto (atributos e método)
//=================================================

class Produto{
    constructor(nome, preço, estoque){
        this.nome = nome 
        this.preço = preço
        this.estoque = estoque
    }    


    exibirInfo(){
        console.log(`${this.nome}: rs ${this.preco} ${this.estoque}`)
    }
}

class pedido{
    constructor(){
        this.itens= {};
        }

        adicionaproduto(produto) {
            this.itens.push(produto.nome)
            console.log(`Adiconado: ${produto.nome}`);
        }
}

const p = new Produto("café", 18, 50)
p.exibirInfo();