class Biblioteca:
    bibliotecas = []
    def __init__(self, nome):
        self.nome = nome
        self.ativo = False
        Biblioteca.bibliotecas.append(self)


    def __str__(self): # metodo especial
        return self.nome
    
    def lista_bibliotecas():
        for biblioteca in Biblioteca.bibliotecas:
            print(f"{biblioteca.nome} | {biblioteca.ativo}")
    
biblioteca_cidade = Biblioteca("Biblioteca da Cidade")
biblioteca_shopping = Biblioteca("Biblioteca do Shopping")


print(biblioteca_cidade)
print(biblioteca_shopping)

Biblioteca.lista_bibliotecas()