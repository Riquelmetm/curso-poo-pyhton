class Foo:
    def __init__(self, x:int):
        self.lista = x

    def __str__(self):
        return f"{self.x}"
    
lista_vazia: list[int] = []
lista_preenchida: list[int] = [1, 2, 3, 4, 5]
lista_preencida_objetos: list[Foo] = [Foo(1), Foo(2), Foo(3), Foo(4), Foo(5)]
print(len(lista_preencida_objetos))
lista_preenchida.append(10)
for i in lista_preenchida:
    print(i)
print("\n")
lista_preenchida.pop(-1)

for i in lista_preenchida:
    print(i)

print("\n")
lista_preenchida.insert(0, 21)

for i in lista_preenchida:
    print(i)

lista_preenchida.pop(0)

for i in lista_preenchida:
    print(i)

print("\n")


lista_preenchida.pop(2)

for i in lista_preenchida:
    print(i)