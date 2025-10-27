import cProfile

class Registro:
    def __init__(self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2

class Media(Registro):
    def calcular(self):
        media = (self.nota1 + self.nota2) / 2
        print(f"A média de {self.nome} foi: {media:.1f}")

def main():
    A1 = Media("Carlos", 6, 6)
    A2 = Media("Mateus", 8, 6)
    A3 = Media("Galego", 7, 9)
    A1.calcular()
    A2.calcular()
    A3.calcular()

if __name__ == "__main__":
    cProfile.run("main()")
