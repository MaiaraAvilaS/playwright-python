#Um arquivo de exemplo chamado file1.txt é fornecido com este exercício. Escreva um script em Python que:
#Abra o arquivo, Leia todo o seu conteúdo e Imprima todo o conteúdo do arquivo.

file = open('file1.txt')
print(file.read())

line = file.readline()
while line != "":
    print(line)
    line = file.readline()