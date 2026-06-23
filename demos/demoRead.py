#leia as linhas e armazene todas as linhas em uma lista
#reverta a lista
#escreva a lista novamente no arquivo

with open('test.txt', 'r') as reader:
    content = reader.readlines() #a, b, c, d, e, f
    reversed(content)            #f, e, d, c, b, a
    with open('text.txt', 'w') as writer:
              for line in reversed(content):
                  writer.write(line)