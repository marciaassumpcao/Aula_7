Set = {1, 2, 3}
# .dd(elemento) simplesmnente adiciona o elemento ao set caso ele não exista
Set.add(4)
print (Set)
#Como o valor (elemento) 1 já existe dentro do set o .add()NÃO adiciobara novamente
#simplesmente não fara nada e o codigo continuara
Set.add(1)
print (Set)

lista=[8,9,10]
tupla = (8,9,10)
# .update ([valor, valor]) Adicionara todos os valores de uma vez ao set
Set.update([5,6,7], lista)
print (Set)
#lista não pode ser adicionadas como uma lista mas somente seus valores 
#já tuplas podem ser adicionadas como um tupla interira ao set
Set.update([tupla], lista)
print (Set)
# .remove(elemento)remove o elemento do Set
#Set.remove(20) como o elemento não existe vai dar erro.
# continua o código

# .discard(elemento) tambem remove o elemento especificado do set
#Set.discard(3)
#print (Set)

