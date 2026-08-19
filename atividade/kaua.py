class Carro:

  def __init__(self, marca, modelo):
    self.marca = marca
    self.modelo = modelo
    self.combustivel = 100

  def acelerar(self):
    print(f"O carro {self.marca} {self.modelo} acelerou.")


class CarroEletrico(Carro):

  def __init__(self, marca, modelo):
    super().__init__(marca, modelo)
    self.combustivel = None  
    self.bateria = 100

  def acelerar(self):
    if self.bateria >= 5:
      self.bateria -= 5
      print(
          f"O carro elétrico acelerou silenciosamente! Bateria restante:"
          f" {self.bateria}%"
      )
    else:
      print("Bateria insuficiente! Recarregue o carro.")

  def recarregar(self):
    self.bateria = 100
    print("Bateria recarregada para 100%.")

  def painel(self):
    print(
        f"Veículo: {self.marca} {self.modelo} | Bateria restante:"
        f" {self.bateria}%"
    )
