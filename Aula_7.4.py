# o que diferencia o set do dicionario é o tratamento de seus valores 
#Seo valor vier como (<chave/key>:<valor>) a variavel é dicionario caso não ela é uma variavel Set
dicionario = {"nome":"patrick", "idade":20}
print (dicionario)

# .keys() retorna as CHAVES/KEYS do dicionario somente
print(dicionario.keys())

# .values() retorna as CHAVES/KEYS do dicionario somente
print(dicionario.values())

# .items() retorna as CHAVES/KEYS do dicionario somente
print(dicionario.items())

#para trocar o alor de uma chave/key nos cahamamos e redeclaramos ela com o valor novo
dicionário["nome"] = "joao"
print(dicionario["nome"])

# .setdefault(<chave/keys>, <valor>) restornma a chave especificada caso a chave/keys
#NÃO EXISITR ele automaticamente criada a chave como valor indicado
dicionario.setdefault("nome", "patrick")

#variavel NovoDicionario exemplo sera criada com os valores de variavel dicionario
#(o dicionario em si)E TAMBEM com chave extra colocada depois do simbolo
NovoDicionario = dicionario |{"Time favorito" : "Manchester United"}
print (NovoDicionario)

#comando .pop(<chave/key>) remove a CHAVE/KEY e seu VALOR com retorno para o VALOR
#reutilizado
print(dicionario.pop("Email"))

#O comando .pop(<chave/keys>, <valor>) removera a chave/key e o seu valor e caso a 
#a chave NÃO EXISTA ele retornara o VALOR INDICADO no comando ao inves de retornar nada
print(dicionario.pop("Aprovado", "Não Encontrado"))

#comando .popitem() removera a ULTIMA CHAVE/KEY e seu valor adicionados
# ao dicionário retornando AMBOS a chave /key e seu valor
print(dicionario.popitem())


#comando del<variavel dicionario>[<chave>] removera a chave/key e seu valor do dicionario
#e não retornara nenhum valor
del dicionario["cidade"]
print (dicionario)

#comando .clear()ira excluir TUDO do dicionario e retornara ele vazio
dicionario.clear()
print(dicionario)

