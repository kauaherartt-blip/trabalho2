class ItemBiblioteca:

  def __init__(self, titulo: str, codigo: int):
    self.titulo = titulo
    self.codigo = codigo
    self.disponivel = True

  def emprestar(self):
    self.disponivel = False

  def devolver(self):
    self.disponivel = True


class Livro(ItemBiblioteca):

  def __init__(self, titulo: str, codigo: int, autor: str, num_paginas: int):
    # Herda os atributos da classe mãe
    super().__init__(titulo, codigo)
    self.autor = autor
    self.num_paginas = num_paginas


class Usuario:

  def __init__(self, nome: str):
    self.nome = nome
    self.itens_emprestados = []

  def pegar_item(self, item: ItemBiblioteca):
    if item.disponivel:
      item.emprestar()
      self.itens_emprestados.append(item)
      print(f" {self.nome} pegou o item '{item.titulo}' emprestado.")
    else:
      print(f" Desculpe, o item '{item.titulo}' não está disponível no momento.")

  def devolver_item(self, item: ItemBiblioteca):
    if item in self.itens_emprestados:
      item.devolver()
      self.itens_emprestados.remove(item)
      print(f" {self.nome} devolveu o item '{item.titulo}' com sucesso.")
    else:
      print(f" O item '{item.titulo}' não está com o usuário {self.nome}.")

  def ver_historico(self):
    print(f"\n--- Itens em posse de: {self.nome} ---")
    if not self.itens_emprestados:
      print("Nenhum item emprestado no momento.")
    else:
      for item in self.itens_emprestados:
        print(f"- {item.titulo} (Código: {item.codigo})")
    print("-" * 35)
