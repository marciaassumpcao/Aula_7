# Criar uma lista com 
# a palavra "SENAC"
#O numero 15
#o numero 5.55
# o calculo 20-12

# com ela criada faça:

#print do item na posição 0(zero) 
#Calculo do item na posição 2 * o item na posição 1
#Resultado do calulo anterior - o item na posição 3
# Desafio: Utilizar o for para printar cada letra da palvra SENACna lista.

Lista = ["SENAC" , 15, 5.55, 20-12]
print (Lista[0])
print (Lista[2]* Lista [1])
print (Lista[2]*Lista[1]-Lista[3])

for i in Lista[0]:
    print (i)

Lista.append("FINAL")
print(Lista)

Lista.insert(3, 25)
print (Lista)

Lista2 = ["Novo começo", "meio", "fim"]
Lista.extend(Lista2)
print(Lista)

