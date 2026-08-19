class Animal:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def fazer_som(self):
        print("Este animal faz um som genérico.")


class Cachorro(Animal):
    def __init__(self, nome, raca):
        # Define a espécie automaticamente como "Canino" via super()
        super().__init__(nome, especie="Canino")
        self.raca = raca

    # Sobrescreve o método da classe mãe (Polimorfismo)
    def fazer_som(self):
        print(f"{self.nome} ({self.raca}) diz: Au Au!")


class Gato(Animal):
    def __init__(self, nome, raca):
        
        super().__init__(nome, especie="Felino")
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} ({self.raca}) diz: Miau!")


class Vaca(Animal):
    def __init__(self, nome, raca):
     
        super().__init__(nome, especie="Bovino")
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} ({self.raca}) diz: Muuu!")



dog = Cachorro("Bob", "Labrador")
cat = Gato("Mia", "Siamês")
cow = Vaca("Mimosa", "Holandesa")


lista_animais = [dog, cat, cow]

print("--- Demonstração do Polimorfismo ---")
for animal in lista_animais:
   
    animal.fazer_som()
