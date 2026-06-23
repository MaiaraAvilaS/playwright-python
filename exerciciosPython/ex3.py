#Crie uma lista chamada fruits que contenha os cinco nomes de frutas abaixo (strings):
#"apple", "banana", "cherry", "date", "elderberry"
#Imprima o primeiro e o último elementos da lista. Use fatiamento (slicing) para imprimir a segunda e a terceira 
#frutas da lista.

fruits = ["apple", "banana", "cherry",  "date",  "elderberry"]

print("First fruit: " + fruits[0])
print("Last fruit: " + fruits[4])
print("Fruits from index 1 to 2:" + str(fruits[1:3])) #lista + string precisa converter a lista para string


