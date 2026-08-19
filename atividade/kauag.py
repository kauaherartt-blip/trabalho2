class Funcionario:

  def __init__(self, nome, cpf, salario):
    self.nome = nome
    self.cpf = cpf
    self.salario = float(salario)

  def exibir_dados(self):
    print(f"Nome: {self.nome}")
    print(f"CPF: {self.cpf}")
    print(f"Salário: R$ {self.salario:,.2f}")

  def aumentar_salario(self, percentual):
    self.salario += self.salario * (percentual / 100)
    print(
        f"Salário de {self.nome} atualizado com sucesso para: R$"
        f" {self.salario:,.2f}"
    )


class Gerente(Funcionario):

  def __init__(self, nome, cpf, salario, setor):
  
    super().__init__(nome, cpf, salario)
    self.setor = setor

  def receber_bonificacao(self):
   
    aumento = self.salario * 0.10
    self.salario += aumento
    print(f"🎉 Parabéns, {self.nome}! Você recebeu uma bonificação de 10%!")
    print(f"Seu novo salário como Gerente de {self.setor} é R$ {self.salario:,.2f}.")
