frutas = ["maça", "Banana", "Laranja", 10, 5.5]

#para chanmar um item da lista o metodo é: <variavel lista>[<posição do item>]
print(frutas[1], frutas[3] + frutas[4])

#para chamar um conjunto de itens da lista o metodo é: <variavel lista>[<posição inicial>:<posição final>]
#Atenção: esse metodo sempre trará os itens inicial até UM ITEM ANTES da posição final
print(frutas[1:5])

# .append(item) adiciona o item ao FINAL da lista
frutas.append(morango)
# .insert(posicao, item) adicionara TODOS OS ITEMS da lista ao FINAL da outra
legumes = ["beterraba", "cenoura", "quiabo", 33 4/3]
frutas.extend (legumes)

# .remove(<valor>) remove SOMENTE a PRIMEIRA INSTANCIA do valor da lista
frutas.remove("laranja")

# .pop(<posição>) remove o item na posição indicada e RETORNA O VALOR PARA REAPROVEITAMENTO 
frutas.pop(1)

# del lista[<posicao>] remove o item na posicao indicada e NAO RETONA NENHUM VALOR
del frutas[0]

# .clear() EXCLUI TODOS OS ITENS DA LISTA RETORNANDO ELA VAZIA
frutas.clear()