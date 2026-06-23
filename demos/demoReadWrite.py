file = open('test.txt')
#ler todo o conteúdo de um arquivo
#print(file.read())
#ler o número de caracteres passando o parametro
#print(file.read(7))
#lê cada linha de cada vez -> timeline()
#print(file.readline())
#print(file.readline())
#file.close()


line = file.readline()
while line != "":
    print(line)
    line = file.readline()