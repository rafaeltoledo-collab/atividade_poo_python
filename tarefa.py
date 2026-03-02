class aluno:
    def __init__(self, nome, idade, nota):
        self.nome = nome
        self.idade = idade
        self.nota = nota

    def apresentar(self):
        print("nome:", self.nome)
        print("idade:", self.idade)
        print("nota:", self.nota)

    def somar_nota(self, pontos):
        self.nota += pontos
        print("nova nota:", self.nota)


aluno1 = aluno("Rafael", 16, 9)
aluno2 = aluno("Maria", 15, 8)
aluno3 = aluno("Samuel", 16, 5)

aluno1.apresentar()
aluno1.somar_nota(1)

aluno2.apresentar()
aluno2.somar_nota(1)

aluno3.apresentar()
aluno3.somar_nota(2)